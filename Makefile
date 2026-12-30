# Python targets run in the locked uv environment (.venv).

# unstable protos are only included in local development and not part of release packages
SENTRY_PROTOS_BUILD_UNSTABLE := 1

.PHONY: update-venv
update-venv:
	uv sync --locked

# Creates .venv and installs the git hooks
.PHONY: setup
setup: update-venv
	uv run --locked pre-commit install

# Python client targets
.PHONY: build-py
build-py:
	SENTRY_PROTOS_BUILD_UNSTABLE=$(SENTRY_PROTOS_BUILD_UNSTABLE) uv run --locked python py/generate.py

.PHONY: package-py
package-py:
	$(MAKE) build-py SENTRY_PROTOS_BUILD_UNSTABLE=0
	cd py && uv build

.PHONY: clean-py
clean-py:
	rm -rf ./py/dist
	rm -rf ./py/sentry_protos
	rm -rf ./py/sentry_protos.egg-info

# Prefer this over bare `uv pip install -e ./py`. Lenient editable mode
# (setuptools MetaPathFinder) breaks mypy package resolution.
.PHONY: install-py-editable
install-py-editable:
	uv pip install -e ./py --config-settings editable_mode=strict

# Rust client targets
.PHONY: build-rust
build-rust:
	SENTRY_PROTOS_BUILD_UNSTABLE=$(SENTRY_PROTOS_BUILD_UNSTABLE) cargo run -p build_sentry_protos

.PHONY: clean-rust
clean-rust:
	cd rust && cargo clean

repodir := $(dir $(abspath $(lastword $(MAKEFILE_LIST))))
.PHONY: update-vendor
update-vendor:
	cd $$(mktemp -d) && \
		git clone -n --depth=1 --filter=tree:0 \
		    https://github.com/protocolbuffers/protobuf && \
		cd protobuf && git sparse-checkout set --no-cone src/google/protobuf && \
		git checkout && rm -rf .git && \
		find . '(' ! -name '*.proto' -a ! -name '*.md' ')' -delete && \
			find . -name '*unittest*' -delete && \
			find . -name 'test_*' -delete && \
	        rm -rf src/google/protobuf/compiler && \
		find . && \
		rm -rf $(repodir)proto/google && \
		mv src/google $(repodir)proto/

.PHONY: build
build: build-py build-rust

# installs protoc if not already installed
.PHONY: ensure-protoc
ensure-protoc:
	@which protoc >/dev/null 2>&1 || ( \
		echo "Installing protoc..." && \
		if [ "$$(uname)" = "Darwin" ]; then \
			brew install protobuf; \
		else \
			echo "Error: Automatic protoc installation not supported on this OS, please install it manually"; \
			exit 1; \
		fi \
	)

.PHONY: docs
docs: ensure-protoc
	protoc ./proto/sentry_protos/*/*/*.proto -I ./proto/ -o ./docs/descriptor.pb --include_source_info
	cd docs && uv run --locked --group docs sabledocs

.PHONY: test-py
test-py:
	PYTHONPATH=py uv run --locked pytest py/tests/
