## 0.148.0

### New Features ✨

- (billing) List contract balances by expiry date by @hybrendan and @claude with @getsantry in [#594](https://github.com/getsentry/sentry-protos/pull/594)

## 0.147.0

### New Features ✨

- (billing) Support expiry dates on monetary balance credits by @hybrendan with @getsantry in [#579](https://github.com/getsentry/sentry-protos/pull/579)

### Internal Changes 🔧

- Bump protobuf, pytest and jinja2 past open advisories by @joshuarli with @sentry-junior in [#593](https://github.com/getsentry/sentry-protos/pull/593)
- Manage Python dependencies with uv and drop devenv by @joshuarli with @sentry-junior in [#591](https://github.com/getsentry/sentry-protos/pull/591)

## 0.146.0

### New Features ✨

- (engagement) Define trial stop endpoint by @volokluev with @getsantry in [#590](https://github.com/getsentry/sentry-protos/pull/590)

## 0.145.0

### New Features ✨

- (engagement) Define trial extension endpoint by @volokluev with @getsantry in [#589](https://github.com/getsentry/sentry-protos/pull/589)

## 0.144.0

### New Features ✨

- (billing) Associate Pay Now intents with the original invoice lease by @volokluev in [#585](https://github.com/getsentry/sentry-protos/pull/585)

## 0.143.0

### New Features ✨

- (billing-platform) Report unallocated spend allocation usage by @hybrendan and @claude with @getsantry in [#571](https://github.com/getsentry/sentry-protos/pull/571)

## 0.142.0

### New Features ✨

- (billing-platform) Add ledger balance expiration by @volokluev with @getsantry in [#582](https://github.com/getsentry/sentry-protos/pull/582)

## 0.141.0

### New Features ✨

- (billing-platform) Add PromoCodeService protobufs by @hybrendan with @getsantry in [#578](https://github.com/getsentry/sentry-protos/pull/578)

### Internal Changes 🔧

- (craft) Stop publishing to internal pypi by @joshuarli with @sentry-junior in [#576](https://github.com/getsentry/sentry-protos/pull/576)

## 0.140.0

### New Features ✨

- (billing) Filter usage by tag within each data category by @Zylphrex with @getsantry in [#577](https://github.com/getsentry/sentry-protos/pull/577)

## 0.139.0

### New Features ✨

- (billing-platform) Add override_term_start_ts to contract rollovers and change billing by @hybrendan and @claude with @getsantry in [#575](https://github.com/getsentry/sentry-protos/pull/575)

## 0.138.0

### New Features ✨

- (billing-platform) Return line items with remaining spend allocation by @hybrendan and @claude in [#572](https://github.com/getsentry/sentry-protos/pull/572)

## 0.137.0

### New Features ✨

- (billing-platform) Add SeatAssignmentRefused event by @noahsmartin with @getsantry in [#570](https://github.com/getsentry/sentry-protos/pull/570)

## 0.136.0

### New Features ✨

- (billing) Add system and superuser Seer usage features by @sehr-m with @getsantry in [#568](https://github.com/getsentry/sentry-protos/pull/568)

## 0.135.0

### New Features ✨

- (billing-platform) Add active subscription invoice and charge refund endpoints by @hybrendan and @claude with @getsantry in [#564](https://github.com/getsentry/sentry-protos/pull/564)

## 0.134.0

### New Features ✨

- (billing-platform) Add Seer wallet leases by @volokluev with @getsantry in [#563](https://github.com/getsentry/sentry-protos/pull/563)

## 0.133.0

### New Features ✨

- (billing-platform) Add SpendAllocation.Change enum to pricing config by @hybrendan and @claude with @getsantry in [#562](https://github.com/getsentry/sentry-protos/pull/562)

## 0.132.0

### New Features ✨

- (billing) Publish low credit balance checks by @volokluev with @getsantry in [#557](https://github.com/getsentry/sentry-protos/pull/557)

## 0.131.0

### New Features ✨

- (billing-alerts) Support credit balance thresholds by @volokluev with @getsantry in [#556](https://github.com/getsentry/sentry-protos/pull/556)

### Internal Changes 🔧

- (release) Bump craft to 3.9.0 and update config by @BYK with @sentry-junior in [#494](https://github.com/getsentry/sentry-protos/pull/494)

## 0.130.0

### New Features ✨

- (snuba) Add routing_hint to TimeSeries request and response by @pbhandari in [#553](https://github.com/getsentry/sentry-protos/pull/553)

## 0.129.0

### New Features ✨

- (billing) Add endpoints to monitor past-due accounts by @noahsmartin with @getsantry in [#551](https://github.com/getsentry/sentry-protos/pull/551)

## 0.128.0

### New Features ✨

- (billing) Accept a usage snapshot in GetSpendAllocationState by @hybrendan and @claude with @getsantry in [#549](https://github.com/getsentry/sentry-protos/pull/549)

## 0.127.0

### New Features ✨

- (billing-platform) Add spend allocation quota services by @hybrendan and @claude in [#425](https://github.com/getsentry/sentry-protos/pull/425)

## 0.126.0

### New Features ✨

- (billing) Add today's usage to the Seer wallet by @billyvg and @claude in [#548](https://github.com/getsentry/sentry-protos/pull/548)

## 0.125.0

### New Features ✨

- (billing) Add Seer wallet expiry by @volokluev with @getsantry and @sentry-junior in [#527](https://github.com/getsentry/sentry-protos/pull/527)

## 0.124.1

### Internal Changes 🔧

- (billing) Add GetSpendAllocationState to the spend allocation service by @hybrendan and @claude with @getsantry in [#544](https://github.com/getsentry/sentry-protos/pull/544)

## 0.124.0

### New Features ✨

- (billing) Add a reserved rate to sales line item pricing by @hybrendan and @claude with @getsantry in [#541](https://github.com/getsentry/sentry-protos/pull/541)

## 0.123.0

### New Features ✨

- (billing) Add feature pricing to SalesConfig by @hybrendan and @claude with @getsantry in [#539](https://github.com/getsentry/sentry-protos/pull/539)

## 0.122.0

### New Features ✨

- (billing) Add Seer proxy feature labels for three callers by @sehr-m with @getsantry in [#538](https://github.com/getsentry/sentry-protos/pull/538)

## 0.121.0

### New Features ✨

- (billing) Add OverrideTermEnd to the contract service by @hybrendan and @claude with @getsantry in [#533](https://github.com/getsentry/sentry-protos/pull/533)

## 0.120.1

### Internal Changes 🔧

- (billing-platform) Move soft caps into SalesConfig by @hybrendan and @claude with @getsantry in [#535](https://github.com/getsentry/sentry-protos/pull/535)

## 0.120.0

### New Features ✨

- (billing) Add ResetProductTrial engagement protos by @dashed with @getsantry in [#519](https://github.com/getsentry/sentry-protos/pull/519)

## 0.119.0

### New Features ✨

- (billing) Add trial package lookups to the package service by @hybrendan and @claude with @getsantry in [#526](https://github.com/getsentry/sentry-protos/pull/526)

### Bug Fixes 🐛

- (devenv) Escape % in the Python download URLs by @mchen-sentry with @sentry-junior in [#525](https://github.com/getsentry/sentry-protos/pull/525)

## 0.118.0

### New Features ✨

- (billing) Report why a Seer credit check denies credit by @volokluev with @sentry-junior and @getsantry in [#524](https://github.com/getsentry/sentry-protos/pull/524)

## 0.117.0

### New Features ✨

- (events) Add subscription trial expiry event by @volokluev with @getsantry in [#520](https://github.com/getsentry/sentry-protos/pull/520)

## 0.116.0

### New Features ✨

- (billing) Report uncapped spend separately in LineItemUsageSummary by @hybrendan with @sentry-junior and @getsantry in [#522](https://github.com/getsentry/sentry-protos/pull/522)

## 0.115.0

### New Features ✨

- (billing) Share Seer billing feature identifiers by @sehr-m with @getsantry in [#521](https://github.com/getsentry/sentry-protos/pull/521)

## 0.114.0

### New Features ✨

#### Billing

- Accept a sales config when provisioning a sales contract by @hybrendan with @getsantry in [#516](https://github.com/getsentry/sentry-protos/pull/516)
- Stage a sales config on pending changes by @hybrendan in [#515](https://github.com/getsentry/sentry-protos/pull/515)

## 0.113.0

### New Features ✨

- (billing) Add a reserved-only billing type for line items by @dashed with @getsantry in [#514](https://github.com/getsentry/sentry-protos/pull/514)

## 0.112.0

### New Features ✨

- (billing) Configure Seer wallet auto top-up by @volokluev with @getsantry in [#511](https://github.com/getsentry/sentry-protos/pull/511)

## 0.111.0

### New Features ✨

- (billing) Add SalesConfig to the contract by @hybrendan in [#512](https://github.com/getsentry/sentry-protos/pull/512)

## 0.110.0

### New Features ✨

- (billing) Add ProvisionSalesContract request and response by @hybrendan with @getsantry in [#510](https://github.com/getsentry/sentry-protos/pull/510)

### Other

- seer wallet autotop up configuration by @volokluev with @sentry-junior in [#509](https://github.com/getsentry/sentry-protos/pull/509)

## 0.109.0

### New Features ✨

- (billing) Stage a billing arrangement on pending changes by @hybrendan with @getsantry in [#508](https://github.com/getsentry/sentry-protos/pull/508)

## 0.108.0

### New Features ✨

- (billing) Read trials by end date and store who started them by @dashed with @getsantry in [#499](https://github.com/getsentry/sentry-protos/pull/499)

## 0.107.0

### New Features ✨

- (billing) Add SeerWalletConfig, deprecate auto top-up protos by @volokluev in [#506](https://github.com/getsentry/sentry-protos/pull/506)

## 0.106.0

### New Features ✨

- (taskbroker) Add BatchUpdateHeartbeat RPC by @evanh and @claude in [#503](https://github.com/getsentry/sentry-protos/pull/503)

## 0.105.0

### New Features ✨

- (billing) Define auto top-up config protos by @volokluev with @getsantry in [#504](https://github.com/getsentry/sentry-protos/pull/504)

## 0.104.0

### New Features ✨

- (taskbroker) Add activation heartbeat and UpdateHeartbeat RPC by @evanh in [#500](https://github.com/getsentry/sentry-protos/pull/500)

## 0.103.0

### New Features ✨

- (billing) Add GetSeerWalletBalance to Seer feature billing by @volokluev with @sentry-junior and @getsantry in [#501](https://github.com/getsentry/sentry-protos/pull/501)

## 0.102.1

### Documentation 📚

- (billing) Document release outcomes for the contract lock by @armenzg with @sentry-junior in [#498](https://github.com/getsentry/sentry-protos/pull/498)

## 0.102.0

### New Features ✨

- (billing) Add open-contract lock endpoint messages by @armenzg and @cursoragent with @getsantry in [#492](https://github.com/getsentry/sentry-protos/pull/492)

## 0.101.0

### New Features ✨

- (billing) Define internal ledger deposit invoices by @volokluev in [#491](https://github.com/getsentry/sentry-protos/pull/491)

## 0.100.0

### New Features ✨

- (eap) Add enrichment attributes trace item type by @vgrozdanic with @getsantry in [#487](https://github.com/getsentry/sentry-protos/pull/487)

## 0.99.0

### New Features ✨

- (billing) Add CheckSeerCredits request and response by @srest2021 with @getsantry and @sentry-junior in [#490](https://github.com/getsentry/sentry-protos/pull/490)

## 0.98.0

### New Features ✨

- (billing) Withdraw credit-only usage on contract rollover by @volokluev with @getsantry in [#488](https://github.com/getsentry/sentry-protos/pull/488)

## 0.97.0

### New Features ✨

- (billing) Declare line-item billing types by @volokluev with @getsantry in [#485](https://github.com/getsentry/sentry-protos/pull/485)

## 0.96.0

### New Features ✨

- (billing) Add deposit ledger protos to the contract service by @volokluev with @getsantry in [#480](https://github.com/getsentry/sentry-protos/pull/480)

## 0.95.0

### New Features ✨

- (billing) Add sponsored checkout and package resolution by @hybrendan with @getsantry in [#484](https://github.com/getsentry/sentry-protos/pull/484)

## 0.94.0

### New Features ✨

- (billing) Expose when PAYG spend exceeds its budget by @hybrendan in [#482](https://github.com/getsentry/sentry-protos/pull/482)

## 0.93.0

### New Features ✨

- (billing) Add ResetSubscriptionTrial engagement protos by @hybrendan in [#481](https://github.com/getsentry/sentry-protos/pull/481)

## 0.92.0

### New Features ✨

- (billing) Add snapshot image data category by @noahsmartin in [#483](https://github.com/getsentry/sentry-protos/pull/483)

## 0.91.0

### New Features ✨

- (billing) Add seer feature billing service protos by @volokluev in [#477](https://github.com/getsentry/sentry-protos/pull/477)

### Bug Fixes 🐛

- (ci) Authenticate setup-protoc to avoid GitHub API rate limits by @volokluev in [#478](https://github.com/getsentry/sentry-protos/pull/478)

## 0.90.0

### New Features ✨

- (billing) Add contract ids to ContractRolledOver by @noahsmartin in [#475](https://github.com/getsentry/sentry-protos/pull/475)

## 0.89.0

### New Features ✨

- (billing) Add customer presentation proto by @hybrendan in [#469](https://github.com/getsentry/sentry-protos/pull/469)
- Add contracts for invoices batch by @noahsmartin in [#473](https://github.com/getsentry/sentry-protos/pull/473)

### Internal Changes 🔧

- Bump Python to 3.11.17 by @hybrendan in [#474](https://github.com/getsentry/sentry-protos/pull/474)

## 0.87.0

### New Features ✨

- (billing) Return daily usage breakdowns from the usage pricer by @noahsmartin in [#472](https://github.com/getsentry/sentry-protos/pull/472)

## 0.86.0

### New Features ✨

- (billing) Add non-granted usage quantity by @brendanhsentry in [#468](https://github.com/getsentry/sentry-protos/pull/468)

## 0.85.0

### New Features ✨

- (billing) Add off-cycle invoice protos by @volokluev in [#463](https://github.com/getsentry/sentry-protos/pull/463)

## 0.84.0

### New Features ✨

- (billing-platform) Add GetOrgsWithoutActiveSeatContract to seat activity service by @volokluev in [#467](https://github.com/getsentry/sentry-protos/pull/467)

## 0.83.0

### New Features ✨

- (billing-platform) Add ListSeats endpoint to seats service by @volokluev in [#465](https://github.com/getsentry/sentry-protos/pull/465)

## 0.82.1

### Internal Changes 🔧

- (billing-platform) Share priced usage with quota consumers by @brendanhsentry in [#464](https://github.com/getsentry/sentry-protos/pull/464)

## 0.82.0

### New Features ✨

- (billing) Define BillingAlert protos by @brendanhsentry in [#462](https://github.com/getsentry/sentry-protos/pull/462)

## 0.81.1

### Internal Changes 🔧

- (billing) Add marketplace service protobufs by @brendanhsentry in [#458](https://github.com/getsentry/sentry-protos/pull/458)

## 0.81.0

### New Features ✨

- (billing) Add invoice customer-receipt visibility fields by @armenzg in [#456](https://github.com/getsentry/sentry-protos/pull/456)

## 0.80.0

### New Features ✨

- (snuba) Add InterpolationMode to TimeSeries RPC by @pbhandari in [#455](https://github.com/getsentry/sentry-protos/pull/455)

## 0.79.0

### New Features ✨

- (billing) Expose external invoice ID by @brendanhsentry in [#454](https://github.com/getsentry/sentry-protos/pull/454)

## 0.78.0

### New Features ✨

- (workflow_engine) Add the TraceItemType for Workflow Engine Evaluations by @saponifi3d in [#451](https://github.com/getsentry/sentry-protos/pull/451)

### Internal Changes 🔧

- Add package change event by @noahsmartin in [#452](https://github.com/getsentry/sentry-protos/pull/452)

## 0.77.0

### New Features ✨

- (billing) Add retry failed charge endpoint protos by @noahsmartin in [#449](https://github.com/getsentry/sentry-protos/pull/449)

## 0.76.1

### Documentation 📚

- (billing) Drop AM2 from blended sample-rate proto comments by @armenzg in [#448](https://github.com/getsentry/sentry-protos/pull/448)

## 0.76.0

### New Features ✨

- (billing) Add AM2 blended sample-rate service boundaries by @armenzg in [#444](https://github.com/getsentry/sentry-protos/pull/444)

## 0.75.3

### Internal Changes 🔧

- Add recurring credit fields for API by @noahsmartin in [#447](https://github.com/getsentry/sentry-protos/pull/447)

## 0.75.2

### Internal Changes 🔧

- (billing-platform) Add vercel charge method by @brendanhsentry in [#445](https://github.com/getsentry/sentry-protos/pull/445)

## 0.75.1

### Internal Changes 🔧

- (billing-platform) External billing provider by @brendanhsentry in [#441](https://github.com/getsentry/sentry-protos/pull/441)

## 0.75.0

### New Features ✨

- (billing) Add request/response for annual contracts ending term by @noahsmartin in [#442](https://github.com/getsentry/sentry-protos/pull/442)

## 0.74.1

### Internal Changes 🔧

- Add new request/response for ending partner billing by @noahsmartin in [#440](https://github.com/getsentry/sentry-protos/pull/440)

## 0.74.0

### New Features ✨

- (billing) Expose product entitlements on line items by @volokluev in [#439](https://github.com/getsentry/sentry-protos/pull/439)

## 0.73.1

### Internal Changes 🔧

- (billing-platform) Add partner billing strategy to billing config by @brendanhsentry in [#438](https://github.com/getsentry/sentry-protos/pull/438)

## 0.73.0

### New Features ✨

- (billing) Add fields for 3D Secure card payments by @skonves in [#430](https://github.com/getsentry/sentry-protos/pull/430)

## 0.72.0

### New Features ✨

- Add all packages proto by @noahsmartin in [#433](https://github.com/getsentry/sentry-protos/pull/433)

## 0.71.3

### Internal Changes 🔧

- (billing-platform) Add snapshot service protos by @brendanhsentry in [#429](https://github.com/getsentry/sentry-protos/pull/429)

## 0.71.2

### Internal Changes 🔧

- Add seer usage data category by @noahsmartin in [#432](https://github.com/getsentry/sentry-protos/pull/432)

## 0.71.1

### Internal Changes 🔧

- (bp) Add max members to package config by @brendanhsentry in [#431](https://github.com/getsentry/sentry-protos/pull/431)

## 0.71.0

### New Features ✨

- (eap) Add `routing_hint` to `TraceItemTable` and `TraceItemDetails` by @ElioDiNino in [#428](https://github.com/getsentry/sentry-protos/pull/428)

## 0.70.1

### Internal Changes 🔧

- Add contract v2 deleting deprecated fields by @noahsmartin in [#415](https://github.com/getsentry/sentry-protos/pull/415)

## 0.70.0

### New Features ✨

- (billing) Add invalid external seat status by @volokluev in [#426](https://github.com/getsentry/sentry-protos/pull/426)

## 0.69.0

### New Features ✨

- (eap) Update trace item AttributeKeyExpression to allow literal values by @edwardgou-sentry in [#424](https://github.com/getsentry/sentry-protos/pull/424)

## 0.68.0

### New Features ✨

- (snuba) Add OP_REGEXP to EAP comparison filters by @pbhandari in [#420](https://github.com/getsentry/sentry-protos/pull/420)

## 0.67.0

### New Features ✨

- Add close invoice endpoint by @noahsmartin in [#423](https://github.com/getsentry/sentry-protos/pull/423)

## 0.66.0

### New Features ✨

- (billing-platform) Define GetProjectedDailyBreakdown endpoint by @armcknight in [#419](https://github.com/getsentry/sentry-protos/pull/419)

## 0.65.0

### New Features ✨

- (billing) Add protobuf definitions for the seats service by @volokluev in [#414](https://github.com/getsentry/sentry-protos/pull/414)

## 0.64.6

- Add PackageFeatureConfigs to PackageConfig proto by @volokluev in [#421](https://github.com/getsentry/sentry-protos/pull/421)

## 0.64.5

### Internal Changes 🔧

- (billing-platform) Add project_id to CalculateContractBudgetQuotasRequest by @brendanhsentry in [#418](https://github.com/getsentry/sentry-protos/pull/418)

## 0.64.3

### Internal Changes 🔧

- (billing-platform) Undo 416; keep returning full contract proto by @brendanhsentry in [#417](https://github.com/getsentry/sentry-protos/pull/417)

## 0.64.2

### Internal Changes 🔧

- (billing-platform) Return contract IDs instead of full contracts by @brendanhsentry in [#416](https://github.com/getsentry/sentry-protos/pull/416)

## 0.64.1

### Internal Changes 🔧

- (AttributeValues) Add arrays to response by @MeredithAnya in [#412](https://github.com/getsentry/sentry-protos/pull/412)

## 0.64.0

### New Features ✨

- (billing-platform) Add checkout cancel_contract protos by @skonves in [#409](https://github.com/getsentry/sentry-protos/pull/409)

## 0.63.1

### New Features ✨

- (billing-platform) Add vercel_id and GetVercelPackages endpoint by @noahsmartin in [#410](https://github.com/getsentry/sentry-protos/pull/410)
- (events) Define BillingPlatformEvent proto messages by @volokluev in [#407](https://github.com/getsentry/sentry-protos/pull/407)

## 0.62.3

### Internal Changes 🔧

- Add new refunds to response by @noahsmartin in [#408](https://github.com/getsentry/sentry-protos/pull/408)

## 0.62.2

### Internal Changes 🔧

- Invoicer refund endpoint by @noahsmartin in [#406](https://github.com/getsentry/sentry-protos/pull/406)

## 0.62.1

### Internal Changes 🔧

- Add tax fields to invoice and contract protos by @noahsmartin in [#404](https://github.com/getsentry/sentry-protos/pull/404)

## 0.62.0

### New Features ✨

- (snuba) Add FUNCTION_FIRST, FUNCTION_LAST, and the RankedBy ranking key by @pbhandari in [#402](https://github.com/getsentry/sentry-protos/pull/402)

## 0.61.1

### Internal Changes 🔧

- (billing-platform) Define GetUsageByProject endpoint by @brendanhsentry in [#403](https://github.com/getsentry/sentry-protos/pull/403)

## 0.61.0

### New Features ✨

- (billing) Add source to EffectiveUnitGrant by @armenzg in [#399](https://github.com/getsentry/sentry-protos/pull/399)

## 0.60.1

### Internal Changes 🔧

- (billing-platform) SpendAllocation user config by @brendanhsentry in [#398](https://github.com/getsentry/sentry-protos/pull/398)

## 0.60.0

### New Features ✨

- (snuba) Add FUNCTION_COLLECT_UNIQUE for array-returning aggregations by @pbhandari in [#393](https://github.com/getsentry/sentry-protos/pull/393)

## 0.59.2

### Internal Changes 🔧

- (billing-platform) Add soft cap types by @brendanhsentry in [#397](https://github.com/getsentry/sentry-protos/pull/397)
- (py) Document strict editable installs for mypy by @armenzg in [#391](https://github.com/getsentry/sentry-protos/pull/391)

## 0.59.1

### Internal Changes 🔧

- (billing-platform) Add ChargeConfig to BillingConfig by @brendanhsentry in [#396](https://github.com/getsentry/sentry-protos/pull/396)

## 0.59.0

### New Features ✨

- (billing-platform) Let the invoicer price contract changes by @skonves in [#395](https://github.com/getsentry/sentry-protos/pull/395)

## 0.58.1

### Internal Changes 🔧

- (billing-platform) Add custom_payg_rate to PAYGBudget by @brendanhsentry in [#394](https://github.com/getsentry/sentry-protos/pull/394)

## 0.58.0

### New Features ✨

- (billing) Add contract-owned retention override config by @dashed in [#370](https://github.com/getsentry/sentry-protos/pull/370)

## 0.57.2

### Internal Changes 🔧

- (billing-platform) Add start_new_term to from checkout service to rollover by @brendanhsentry in [#392](https://github.com/getsentry/sentry-protos/pull/392)

## 0.57.1

### Internal Changes 🔧

- (billing-platform) More EngagementService protobufs by @brendanhsentry in [#390](https://github.com/getsentry/sentry-protos/pull/390)

## 0.57.0

### New Features ✨

- (snuba) Add RequestMeta.standard_retention_days by @MeredithAnya in [#226](https://github.com/getsentry/sentry-protos/pull/226)

### Internal Changes 🔧

- (billing-platform) Define trial dataclasses as protobufs by @brendanhsentry in [#389](https://github.com/getsentry/sentry-protos/pull/389)

## 0.56.0

### New Features ✨

- (billing-platform) Add Activation.Change enum to pricing config by @skonves in [#388](https://github.com/getsentry/sentry-protos/pull/388)

## 0.55.0

### New Features ✨

- (billing) Add has_remaining_capacity by @armenzg in [#384](https://github.com/getsentry/sentry-protos/pull/384)

## 0.54.0

### New Features ✨

- (snuba) Add last_seen to EAP attribute names, readable and sortable by @phacops in [#387](https://github.com/getsentry/sentry-protos/pull/387)

## 0.53.1

### Internal Changes 🔧

- (billing-platform) Add is_enabled to RateCard by @brendanhsentry in [#386](https://github.com/getsentry/sentry-protos/pull/386)

## 0.53.0

### New Features ✨

- (billing-platform) Add override_package_uid to usage pricer GetPriceForContractRequest by @skonves in [#382](https://github.com/getsentry/sentry-protos/pull/382)

## 0.52.0

### New Features ✨

- (taskbroker) Mark Callback URL Field as Deprecated by @george-sentry in [#385](https://github.com/getsentry/sentry-protos/pull/385)

## 0.51.0

### New Features ✨

- (billing-platform) Immediate contract-change protos for checkout by @skonves in [#374](https://github.com/getsentry/sentry-protos/pull/374)

## 0.50.4

### Internal Changes 🔧

- (billing-platform) Add can_product_trial to line items by @brendanhsentry in [#383](https://github.com/getsentry/sentry-protos/pull/383)

## 0.50.3

- add interface to simulate usage pricer with different usage data by @volokluev in [#381](https://github.com/getsentry/sentry-protos/pull/381)

## 0.50.2

### Internal Changes 🔧

- (snuba) HAS_ANY/HAS_ALL for array attribute key type comparisons by @MeredithAnya in [#378](https://github.com/getsentry/sentry-protos/pull/378)

## 0.50.1

### Internal Changes 🔧

- (billing-platform) Add package_uid to Trial proto by @brendanhsentry in [#380](https://github.com/getsentry/sentry-protos/pull/380)

## 0.50.0

### New Features ✨

- (billing) Add BustQuotasCache endpoint protos by @armenzg in [#379](https://github.com/getsentry/sentry-protos/pull/379)

## 0.49.1

### Internal Changes 🔧

- Add line item types for invoice analytics by @noahsmartin in [#377](https://github.com/getsentry/sentry-protos/pull/377)

## 0.49.0

### New Features ✨

- (billing) Add retention to pricing package by @dashed in [#369](https://github.com/getsentry/sentry-protos/pull/369)

### Internal Changes 🔧

- (billing-platform) BalanceService protobufs by @brendanhsentry in [#376](https://github.com/getsentry/sentry-protos/pull/376)

## 0.48.0

### New Features ✨

- (billing) Add common retention policy types by @dashed in [#368](https://github.com/getsentry/sentry-protos/pull/368)

## 0.47.0

### New Features ✨

- (snuba) Add SEMVER sort option to EAP OrderBy messages by @phacops in [#375](https://github.com/getsentry/sentry-protos/pull/375)

## 0.46.0

### New Features ✨

- (snuba) Add LIMIT BY support to TraceItemTableRequest by @phacops in [#373](https://github.com/getsentry/sentry-protos/pull/373)

## 0.45.1

### Internal Changes 🔧

- (billing-platform) Add source and source_id when creating RecurringCredits by @brendanhsentry in [#366](https://github.com/getsentry/sentry-protos/pull/366)

## 0.45.0

### New Features ✨

- (billing-platform) Add contract add_user_configs endpoint by @skonves in [#365](https://github.com/getsentry/sentry-protos/pull/365)

## 0.44.3

### Internal Changes 🔧

- Add endpoint for previewing next bill by @noahsmartin in [#359](https://github.com/getsentry/sentry-protos/pull/359)

## 0.44.2

### Internal Changes 🔧

- (billing-platform) CreateContractRequest sponsorship_type by @brendanhsentry in [#363](https://github.com/getsentry/sentry-protos/pull/363)

## 0.44.1

### Internal Changes 🔧

- (billing-platform) Add sponsored_type to pending change by @brendanhsentry in [#361](https://github.com/getsentry/sentry-protos/pull/361)

## 0.44.0

### New Features ✨

- (seer) Add v2alpha SeerService with GetModels by @chromy in [#362](https://github.com/getsentry/sentry-protos/pull/362)

### Internal Changes 🔧

- Add team Claude Code allow list for Makefile workflows by @chromy in [#357](https://github.com/getsentry/sentry-protos/pull/357)

## 0.43.3

### Internal Changes 🔧

- (billing) Rename manual-payment protos to charge-lock surface semantics by @armcknight in [#347](https://github.com/getsentry/sentry-protos/pull/347)
- (codeowners) Add Seer ownership by @sentry-junior in [#358](https://github.com/getsentry/sentry-protos/pull/358)

## 0.43.2

### Internal Changes 🔧

- (seer) Remove unused seer/v1 protos by @chromy in [#356](https://github.com/getsentry/sentry-protos/pull/356)

## 0.43.1

### Internal Changes 🔧

#### Billing Platform

- Add sponsored_type to CreateContractRequest by @brendanhsentry in [#360](https://github.com/getsentry/sentry-protos/pull/360)
- Add SponsorshipConfig to Contract by @brendanhsentry in [#355](https://github.com/getsentry/sentry-protos/pull/355)

#### Other

- (buf) Use a workspace-local cache directory by @armenzg in [#275](https://github.com/getsentry/sentry-protos/pull/275)

## 0.43.0

### New Features ✨

- (billing) Add PackageOption/PackageCatalog domain model by @skonves in [#350](https://github.com/getsentry/sentry-protos/pull/350)

## 0.42.2

### Internal Changes 🔧

- (billing-platform) Convert recurring credit dataclasses into protobufs by @brendanhsentry in [#351](https://github.com/getsentry/sentry-protos/pull/351)

## 0.42.1

### Internal Changes 🔧

- Add reserved line item spend by @noahsmartin in [#353](https://github.com/getsentry/sentry-protos/pull/353)

## 0.42.0

### New Features ✨

- (billing) Protos for platform Pay Now webhook loop by @armcknight in [#345](https://github.com/getsentry/sentry-protos/pull/345)

## 0.41.2

### Internal Changes 🔧

- Add total quantity by @noahsmartin in [#349](https://github.com/getsentry/sentry-protos/pull/349)

## 0.41.1

### Internal Changes 🔧

- (billing-platform) Get all contracts for organization by @brendanhsentry in [#348](https://github.com/getsentry/sentry-protos/pull/348)

## 0.41.0

### New Features ✨

- (billing) Protos for Pay Now / charge materialization endpoints by @armcknight in [#338](https://github.com/getsentry/sentry-protos/pull/338)

## 0.40.0

### New Features ✨

- (eap) Add sort type to EAP OrderBy messages by @phacops in [#346](https://github.com/getsentry/sentry-protos/pull/346)

## 0.39.0

### New Features ✨

- (snuba) Allow customizing attribute sort (default or natural) by @phacops in [#334](https://github.com/getsentry/sentry-protos/pull/334)

## 0.38.0

### New Features ✨

- (eap) Add filter support to ExportTraceItemsRequest endpoint by @pbhandari in [#343](https://github.com/getsentry/sentry-protos/pull/343)

## 0.37.3

### Internal Changes 🔧

- (billing-platform) Include previous contract id in contract proto by @brendanhsentry in [#341](https://github.com/getsentry/sentry-protos/pull/341)

## 0.37.2

### Internal Changes 🔧

- Add legacy data category field to line items by @noahsmartin in [#340](https://github.com/getsentry/sentry-protos/pull/340)

## 0.37.1

### Internal Changes 🔧

- (billing-platform) Add new contract id in RolloverContractResponse by @brendanhsentry in [#337](https://github.com/getsentry/sentry-protos/pull/337)

## 0.37.0

### New Features ✨

- (billing) Add budget quota protos by @volokluev in [#333](https://github.com/getsentry/sentry-protos/pull/333)

## 0.36.1

- add  reserved_budget_exhausted field behavior by @volokluev in [#335](https://github.com/getsentry/sentry-protos/pull/335)

## 0.36.0

### New Features ✨

- (billing-platform) Add daily usage breakdown endpoint protos by @skonves in [#321](https://github.com/getsentry/sentry-protos/pull/321)

## 0.35.0

### New Features ✨

- (eap) Add typed array types for int/double/bool/string by @phacops in [#332](https://github.com/getsentry/sentry-protos/pull/332)

## 0.34.2

### Internal Changes 🔧

- (billing-platform) Split up monetary and unit grants by @brendanhsentry in [#331](https://github.com/getsentry/sentry-protos/pull/331)

## 0.34.1

### Internal Changes 🔧

- Add payment config details by @noahsmartin in [#328](https://github.com/getsentry/sentry-protos/pull/328)

## 0.34.0

### New Features ✨

- (attributes) Add filter mode by @wmak in [#327](https://github.com/getsentry/sentry-protos/pull/327)

## 0.33.1

### Internal Changes 🔧

- (billing-platform) Add trial limits to package line items by @brendanhsentry in [#325](https://github.com/getsentry/sentry-protos/pull/325)

### Other

- Add allow_payg field to PackageConfig by @noahsmartin in [#326](https://github.com/getsentry/sentry-protos/pull/326)

## 0.33.0

### New Features ✨

- (snuba) Add conversation_id and session_id to TraceItem by @phacops in [#324](https://github.com/getsentry/sentry-protos/pull/324)

## 0.32.5

### Internal Changes 🔧

- (billing-platform) Carry tax_transaction_code on contract create/rollover requests by @dashed in [#319](https://github.com/getsentry/sentry-protos/pull/319)

## 0.32.4

- Add budget exhaustion field to UsagePricer by @volokluev in [#323](https://github.com/getsentry/sentry-protos/pull/323)

## 0.32.3

### Internal Changes 🔧

- Add protos fields for customer subscription API by @noahsmartin in [#322](https://github.com/getsentry/sentry-protos/pull/322)

## 0.32.2

### Internal Changes 🔧

- Add supports on demand by @noahsmartin in [#318](https://github.com/getsentry/sentry-protos/pull/318)

## 0.32.1

### Internal Changes 🔧

- (billing-platform) Add clear_user_parameter to PendingChange by @brendanhsentry in [#320](https://github.com/getsentry/sentry-protos/pull/320)

## 0.32.0

### New Features ✨

- (snuba) Opt-in ordering for TraceItemAttributeNames (order_by + response count) by @phacops in [#316](https://github.com/getsentry/sentry-protos/pull/316)

## 0.31.2

### Internal Changes 🔧

- (billing-platform) Active grants endpoint by @brendanhsentry in [#310](https://github.com/getsentry/sentry-protos/pull/310)

## 0.31.1

### Internal Changes 🔧

- (billing-platform) Add protos for start_trial endpoint by @brendanhsentry in [#314](https://github.com/getsentry/sentry-protos/pull/314)

## 0.31.0

### New Features ✨

- (billing) Added retry charge endpoint protos by @krithikravi in [#313](https://github.com/getsentry/sentry-protos/pull/313)

## 0.30.1

### Internal Changes 🔧

- (billing-platform) Active trials endpoint by @brendanhsentry in [#309](https://github.com/getsentry/sentry-protos/pull/309)

## 0.30.0

### New Features ✨

- (billing-platform) Add BillingDetailsService.get_card_location endpoint by @dashed in [#311](https://github.com/getsentry/sentry-protos/pull/311)

## 0.29.0

### New Features ✨

- (billing-platform) Add ChargeService.list_refunds_by_invoice endpoint (REVENG-157) by @armcknight in [#305](https://github.com/getsentry/sentry-protos/pull/305)

## 0.28.0

### New Features ✨

- (billing-platform) Add refund types + record_charge_refunds/handle_charge_refunded endpoints (REVENG-157) by @armcknight in [#303](https://github.com/getsentry/sentry-protos/pull/303)

### Other

- Add admin_title field to PackageConfig by @noahsmartin in [#308](https://github.com/getsentry/sentry-protos/pull/308)

## 0.27.1

### Internal Changes 🔧

- (billing-platform) Use TieredPricingRate in SharedLineItemPool by @brendanhsentry in [#302](https://github.com/getsentry/sentry-protos/pull/302)

## 0.27.0

### New Features ✨

- (billing) Add has_card_on_file to StripePaymentData by @skonves in [#301](https://github.com/getsentry/sentry-protos/pull/301)

## 0.26.1

### Internal Changes 🔧

- (billing) Add endpoint to create grants by @brendanhsentry in [#299](https://github.com/getsentry/sentry-protos/pull/299)

## 0.26.0

### New Features ✨

- Add checkout service by @noahsmartin in [#297](https://github.com/getsentry/sentry-protos/pull/297)

## 0.25.1

### Internal Changes 🔧

- Add end contract immediately protos by @noahsmartin in [#296](https://github.com/getsentry/sentry-protos/pull/296)

## 0.25.0

### New Features ✨

- (billing-platform) Add ChargeService.GetChargeByStripeId endpoint by @armcknight in [#289](https://github.com/getsentry/sentry-protos/pull/289)

## 0.24.0

### New Features ✨

- (billing) Add tax_number to BillingDetails by @dashed in [#286](https://github.com/getsentry/sentry-protos/pull/286)

## 0.23.0

### New Features ✨

- (billing) Add optional type to InvoiceLineItem by @dashed in [#293](https://github.com/getsentry/sentry-protos/pull/293)

## 0.22.3

### Internal Changes 🔧

- (billing) Added flexible price to shared line item pools by @krithikravi in [#294](https://github.com/getsentry/sentry-protos/pull/294)

## 0.22.2

### Internal Changes 🔧

- Add flexible price by @noahsmartin in [#288](https://github.com/getsentry/sentry-protos/pull/288)

## 0.22.1

### Internal Changes 🔧

- Pass shared line item details through RateCard by @brendanhsentry in [#285](https://github.com/getsentry/sentry-protos/pull/285)

## 0.22.0

### New Features ✨

- Add a batched endpoint for taskbroker status updates by @evanh in [#283](https://github.com/getsentry/sentry-protos/pull/283)

## 0.21.0

### New Features ✨

- (billing-platform) Add uncapped_rate to RateCard by @brendanhsentry in [#282](https://github.com/getsentry/sentry-protos/pull/282)

## 0.20.0

### New Features ✨

- (billing) Added support for reserved budgets by @krithikravi in [#281](https://github.com/getsentry/sentry-protos/pull/281)

## 0.19.0

### New Features ✨

- (billing-platform) Add uncapped_rate to LineItemConfig by @brendanhsentry in [#280](https://github.com/getsentry/sentry-protos/pull/280)

## 0.18.0

### New Features ✨

- (billing) Add GrantSource, source field, and GetEffectiveGrants protos by @dashed in [#268](https://github.com/getsentry/sentry-protos/pull/268)

## 0.17.0

### New Features ✨

- (billing-platform) Support add-on line items by @brendanhsentry in [#279](https://github.com/getsentry/sentry-protos/pull/279)

## 0.16.2

### Internal Changes 🔧

- Add pending change to rollover contract and create APIs by @noahsmartin in [#277](https://github.com/getsentry/sentry-protos/pull/277)

## 0.16.1

### Internal Changes 🔧

- Add month interval to create and bill by @noahsmartin in [#278](https://github.com/getsentry/sentry-protos/pull/278)

## 0.16.0

### New Features ✨

- Add pending change service by @noahsmartin in [#276](https://github.com/getsentry/sentry-protos/pull/276)

## 0.15.0

### New Features ✨

- (devenv) Guard sentry-protos worktree basename mismatches by @armenzg in [#270](https://github.com/getsentry/sentry-protos/pull/270)

### Internal Changes 🔧

- (billing) Split package support and contract month interval by @armenzg in [#269](https://github.com/getsentry/sentry-protos/pull/269)
- (deps) Widen grpcio ranges for modern Python by @armenzg in [#271](https://github.com/getsentry/sentry-protos/pull/271)
- (python) Use .python-version as single source of truth by @armenzg in [#272](https://github.com/getsentry/sentry-protos/pull/272)

## 0.14.0

### New Features ✨

- (billing-platform) Add charge-disputed handler + charge lookup endpoints by @armcknight in [#267](https://github.com/getsentry/sentry-protos/pull/267)

## 0.13.0

### New Features ✨

- (billing-platform) Add bare-minimum Grant proto for Engagement Service by @dashed in [#238](https://github.com/getsentry/sentry-protos/pull/238)

## 0.12.0

### New Features ✨

- (trace-item-values) Add counts to response by @wmak in [#263](https://github.com/getsentry/sentry-protos/pull/263)

## 0.11.0

### New Features ✨

- (taskbroker) Add delay_on_retry to SetTaskStatusRequest by @untitaker in [#262](https://github.com/getsentry/sentry-protos/pull/262)

### Internal Changes 🔧

- Limit PR workflow to proto and Buf config changes by @armenzg in [#261](https://github.com/getsentry/sentry-protos/pull/261)

## 0.10.0

### New Features ✨

- (billing) Added upsert response+request messages(REVENG-78) by @krithikravi in [#257](https://github.com/getsentry/sentry-protos/pull/257)

### Internal Changes 🔧

- (release) Auto-release when proto schemas change on main by @armenzg in [#260](https://github.com/getsentry/sentry-protos/pull/260)

## 0.9.0

### New Features ✨

- (billing) Add address to CreateContractRequest by @armenzg in [#256](https://github.com/getsentry/sentry-protos/pull/256)

### Bug Fixes 🐛

- Update craft minVersion to 2.14.0 for auto-versioning support by @armenzg in [#259](https://github.com/getsentry/sentry-protos/pull/259)

### Internal Changes 🔧

- Bump version to 0.8.33 by @armenzg in [#258](https://github.com/getsentry/sentry-protos/pull/258)

## 0.8.33

### Internal Changes 🔧

- Version bump to 0.8.33

## 0.8.32

### New Features ✨

#### Billing

- AccountService request and response messages(REVENG-76) by @krithikravi in [#255](https://github.com/getsentry/sentry-protos/pull/255)
- Added account protos(REVENG-79) by @krithikravi in [#254](https://github.com/getsentry/sentry-protos/pull/254)
- Added QuotaConfig protos(REVENG-74) by @krithikravi in [#253](https://github.com/getsentry/sentry-protos/pull/253)

#### Other

- (taskbroker) Add max_attempts to SetTaskStatusRequest by @untitaker in [#251](https://github.com/getsentry/sentry-protos/pull/251)

## 0.8.31

### Internal Changes 🔧

- Add max usage ts by @noahsmartin in [#252](https://github.com/getsentry/sentry-protos/pull/252)

## 0.8.30

### New Features ✨

- Add protos for handling stripe webhooks by @noahsmartin in [#248](https://github.com/getsentry/sentry-protos/pull/248)

## 0.8.29

### New Features ✨

- Add org metadata endpoint to billing details by @noahsmartin in [#247](https://github.com/getsentry/sentry-protos/pull/247)

## 0.8.28

### Bug Fixes 🐛

- Use sys.executable in generate.py and bump buf pre-commit hook by @armenzg in [#244](https://github.com/getsentry/sentry-protos/pull/244)

### Internal Changes 🔧

- Add retry details to failed charge response by @noahsmartin in [#246](https://github.com/getsentry/sentry-protos/pull/246)

## 0.8.27

### New Features ✨

- Add mark paid and mark failed invoice endpoints by @noahsmartin in [#245](https://github.com/getsentry/sentry-protos/pull/245)

## 0.8.26

### New Features ✨

- Add list invoices endpoint by @noahsmartin in [#243](https://github.com/getsentry/sentry-protos/pull/243)

### Other

- billing code to tag revenue team by @armenzg in [#241](https://github.com/getsentry/sentry-protos/pull/241)

## 0.8.25

### Internal Changes 🔧

- (billing-platform) Add millisecond base unit by @brendanhsentry in [#237](https://github.com/getsentry/sentry-protos/pull/237)
- Pass org_id through pdf requests by @noahsmartin in [#242](https://github.com/getsentry/sentry-protos/pull/242)
- Add address to rollover contract request by @noahsmartin in [#239](https://github.com/getsentry/sentry-protos/pull/239)
- Add address fields to invoice by @noahsmartin in [#236](https://github.com/getsentry/sentry-protos/pull/236)

## 0.8.24

### New Features ✨

- Add create contract endpoint to invoicer by @noahsmartin in [#235](https://github.com/getsentry/sentry-protos/pull/235)

## 0.8.23

### New Features ✨

- (billing) Add payment config to charge service by @volokluev in [#229](https://github.com/getsentry/sentry-protos/pull/229)

## 0.8.22

### Internal Changes 🔧

- Add invoicing fields to create contract endpoint by @noahsmartin in [#234](https://github.com/getsentry/sentry-protos/pull/234)
- Add invoice guid by @noahsmartin in [#230](https://github.com/getsentry/sentry-protos/pull/230)
- Format proto files with buf formatter by @volokluev in [#231](https://github.com/getsentry/sentry-protos/pull/231)
- Add line item quantity in usage pricer response by @noahsmartin in [#220](https://github.com/getsentry/sentry-protos/pull/220)
- Add plan family to package by @noahsmartin in [#219](https://github.com/getsentry/sentry-protos/pull/219)

## 0.8.21

### Internal Changes 🔧

- (billing-platform) Update seat based usage proto by @brendanhsentry in [#227](https://github.com/getsentry/sentry-protos/pull/227)

## 0.8.20

### New Features ✨

- Add endpoint for generating invoice PDF by @noahsmartin in [#225](https://github.com/getsentry/sentry-protos/pull/225)
- Add create contract endpoint by @noahsmartin in [#221](https://github.com/getsentry/sentry-protos/pull/221)

### Internal Changes 🔧

- Add fields to billing details by @noahsmartin in [#223](https://github.com/getsentry/sentry-protos/pull/223)
- Add fields to invoice proto that are used by the invoice PDF by @noahsmartin in [#224](https://github.com/getsentry/sentry-protos/pull/224)
- Add watermark for usage pricer start by @noahsmartin in [#222](https://github.com/getsentry/sentry-protos/pull/222)
- Make package id a uid by @noahsmartin in [#218](https://github.com/getsentry/sentry-protos/pull/218)
- Add last_usage_ts for usage pricer watermark by @noahsmartin in [#217](https://github.com/getsentry/sentry-protos/pull/217)
- Update contract protos by @noahsmartin in [#216](https://github.com/getsentry/sentry-protos/pull/216)

## 0.8.19

### New Features ✨

- Add billing details service interface by @noahsmartin in [#214](https://github.com/getsentry/sentry-protos/pull/214)

## 0.8.18

### New Features ✨

- (billing-platform) Update UsagePricer protos by @brendanhsentry in [#212](https://github.com/getsentry/sentry-protos/pull/212)

### Internal Changes 🔧

- Convert GetUninvoicedContractsResponse to return contract_ids by @noahsmartin in [#213](https://github.com/getsentry/sentry-protos/pull/213)

## 0.8.17

### New Features ✨

- (billing) Add invoice, list charges, and rollover endpoints by @noahsmartin in [#211](https://github.com/getsentry/sentry-protos/pull/211)

## 0.8.16

### New Features ✨

- (billing) Add charge service and capture charge endpoint by @noahsmartin in [#206](https://github.com/getsentry/sentry-protos/pull/206)
- (billing-platform) Add RateCard protos by @brendanhsentry in [#205](https://github.com/getsentry/sentry-protos/pull/205)

### Internal Changes 🔧

- Add endpoint for usage price given contract by @noahsmartin in [#210](https://github.com/getsentry/sentry-protos/pull/210)

## 0.8.15

### New Features ✨

- (billing) Define request and response messages for package service by @krithikravi in [#208](https://github.com/getsentry/sentry-protos/pull/208)

### Internal Changes 🔧

- Add contract request by id by @noahsmartin in [#209](https://github.com/getsentry/sentry-protos/pull/209)

## 0.8.14

### New Features ✨

- (billing-platform) Package service protos by @volokluev in [#201](https://github.com/getsentry/sentry-protos/pull/201)
- Add default value to attribute aggregations by @wmak in [#203](https://github.com/getsentry/sentry-protos/pull/203)

## 0.8.13

### New Features ✨

- (billing) Add invoicer service and uninvoiced contracts endpoint by @noahsmartin in [#200](https://github.com/getsentry/sentry-protos/pull/200)
- (taskbroker) Introduce parameters_bytes. by @untitaker in [#199](https://github.com/getsentry/sentry-protos/pull/199)

## 0.8.12

- Add new billing data categories by @noahsmartin in [#197](https://github.com/getsentry/sentry-protos/pull/197)

## 0.8.11

### Internal Changes 🔧

- Add new spans_indexed usage proto by @noahsmartin in [#196](https://github.com/getsentry/sentry-protos/pull/196)

## 0.8.10

### New Features ✨

#### Billing

- Add endpoint for fetching orgs with usage by @brendanhsentry in [#194](https://github.com/getsentry/sentry-protos/pull/194)
- Add date to GetContractRequest by @brendanhsentry in [#193](https://github.com/getsentry/sentry-protos/pull/193)

## 0.8.9

### Bug Fixes 🐛

- (eap) Allow flexible vcc types by @xurui-c in [#189](https://github.com/getsentry/sentry-protos/pull/189)

## 0.8.8

### New Features ✨

- (billing) Add UsagePricer endpoint by @brendanhsentry in [#191](https://github.com/getsentry/sentry-protos/pull/191)

### Internal Changes 🔧

- Pin GitHub Actions to full-length commit SHAs by @joshuarli in [#192](https://github.com/getsentry/sentry-protos/pull/192)

## 0.8.7

### Internal Changes 🔧

- Add data categories for usage service by @noahsmartin in [#188](https://github.com/getsentry/sentry-protos/pull/188)

## 0.8.6

### New Features ✨

- (billing) Added trial, credit and constituent protos by @krithikravi in [#184](https://github.com/getsentry/sentry-protos/pull/184)

## 0.8.5

### New Features ✨

#### Taskbroker

- Add Callback URL to `PushTaskRequest` by @james-mcnulty in [#187](https://github.com/getsentry/sentry-protos/pull/187)
- Create Worker Service by @james-mcnulty in [#186](https://github.com/getsentry/sentry-protos/pull/186)

## 0.8.4

### New Features ✨

- (billing) Add category filtering to GetUsageRequest by @dashed in [#183](https://github.com/getsentry/sentry-protos/pull/183)

### Bug Fixes 🐛

- (rust) Fix broken module tree for nested proto packages by @dashed in [#185](https://github.com/getsentry/sentry-protos/pull/185)

## 0.8.3

### New Features ✨

- Add billing platform usage service proto by @noahsmartin in [#175](https://github.com/getsentry/sentry-protos/pull/175)

## 0.8.2

### Bug Fixes 🐛

- (billing) Added unsigned int reserved_units and ondemand fields by @krithikravi in [#181](https://github.com/getsentry/sentry-protos/pull/181)

## 0.8.1

### New Features ✨

- (billing) Add Contract request and response messages by @brendanhsentry in [#180](https://github.com/getsentry/sentry-protos/pull/180)

## 0.8.0

### New Features ✨

- (billing) Contract protobuf by @brendanhsentry in [#179](https://github.com/getsentry/sentry-protos/pull/179)

## 0.7.1

### New Features ✨

- (config-issues) Add new `PROCESSING_ERROR` item type by @wedamija in [#178](https://github.com/getsentry/sentry-protos/pull/178)
- Add DataCategory enum proto by @noahsmartin in [#176](https://github.com/getsentry/sentry-protos/pull/176)

## 0.7.0

### New Features ✨

- Add outcomes to TraceItem by @MeredithAnya in [#174](https://github.com/getsentry/sentry-protos/pull/174)

## 0.6.0

### New Features ✨

#### Snuba

- Add ConditionalFormula to Column proto for EAP queries by @phacops in [#173](https://github.com/getsentry/sentry-protos/pull/173)
- Add AnyAttributeFilter for searching across all attributes by @phacops in [#172](https://github.com/getsentry/sentry-protos/pull/172)

#### Other

- Add AttributeKeyExpression for multi-column aggregations by @kylemumma in [#171](https://github.com/getsentry/sentry-protos/pull/171)
- Deprecate AttributeAggregation in favor of AttributeConditionalAggregation by @kylemumma in [#170](https://github.com/getsentry/sentry-protos/pull/170)

## 0.5.0

### New Features ✨

- (snuba) Add TRACE_ITEM_TYPE_USER_SESSION by @noahsmartin in [#167](https://github.com/getsentry/sentry-protos/pull/167)

### Internal Changes 🔧

- (rust) Update tonic/prost to 0.14 by @Dav1dde in [#165](https://github.com/getsentry/sentry-protos/pull/165)
- Revert buf exceptions by @markstory in [#169](https://github.com/getsentry/sentry-protos/pull/169)
- Remove unused protobufs from prototyping by @markstory in [#168](https://github.com/getsentry/sentry-protos/pull/168)
- Deprecate unused protos by @markstory in [#166](https://github.com/getsentry/sentry-protos/pull/166)

## 0.4.14

### New Features ✨

- (snuba) Add last_seen field to AttributeDistribution Bucket by @phacops in [#164](https://github.com/getsentry/sentry-protos/pull/164)

## 0.4.13

### New Features ✨

- (snuba) Add FUNCTION_ANY aggregation function by @phacops in [#163](https://github.com/getsentry/sentry-protos/pull/163)

## 0.4.12

### New Features ✨

- (eap) Add limit to export endpoint's request by @xurui-c in [#162](https://github.com/getsentry/sentry-protos/pull/162)

### Build / dependencies / internal 🔧

- (release) Switch from action-prepare-release to Craft by @BYK in [#161](https://github.com/getsentry/sentry-protos/pull/161)

## 0.4.11

- feat(tasks) Add usecase to TaskActivation & rpc methods. by @markstory in [#157](https://github.com/getsentry/sentry-protos/pull/157)

## 0.4.10

### New Features ✨

- feat(preprod): add preprod item type by @trevor-e in [#159](https://github.com/getsentry/sentry-protos/pull/159)

## 0.4.9

### New Features ✨

- feat(eap): add data export endpoint for GDPR purposes by @xurui-c in [#158](https://github.com/getsentry/sentry-protos/pull/158)

## 0.4.8

### New Features ✨

- feat: Add trace item type attachment by @jjbayer in [#156](https://github.com/getsentry/sentry-protos/pull/156)

## 0.4.7

- feat: add attribute allow list to TraceItemStats by @kylemumma in [#154](https://github.com/getsentry/sentry-protos/pull/154)
- fix: Do not publish crate here to build only to generate Rust bindings by @phacops in [#155](https://github.com/getsentry/sentry-protos/pull/155)
- feat(eap): Add an array type with support for any value type by @phacops in [#153](https://github.com/getsentry/sentry-protos/pull/153)
- remove v1alpha protos, stale README by @onewland in [#152](https://github.com/getsentry/sentry-protos/pull/152)
- add LOW_PRIORITY query mode enum by @onewland in [#151](https://github.com/getsentry/sentry-protos/pull/151)
- feat(eap): add client only and server only extrapolation modes by @davidtsuk in [#150](https://github.com/getsentry/sentry-protos/pull/150)
- feat(profiling): add item_type for profile functions by @viglia in [#148](https://github.com/getsentry/sentry-protos/pull/148)
- ref(tracemetrics): Add metric item type by @k-fish in [#147](https://github.com/getsentry/sentry-protos/pull/147)
- add occurrence item type to capture errors/issue occurrences by @onewland in [#146](https://github.com/getsentry/sentry-protos/pull/146)
- Add end_pagination field in page token by @volokluev in [#145](https://github.com/getsentry/sentry-protos/pull/145)
- add DeleteTrace endpoint request/response by @onewland in [#144](https://github.com/getsentry/sentry-protos/pull/144)
- feat(eap): add page tokens to the get trace endpoint for pagination by @davidtsuk in [#143](https://github.com/getsentry/sentry-protos/pull/143)
- feat: add heatmap type to traceitemstats by @kylemumma in [#142](https://github.com/getsentry/sentry-protos/pull/142)
- Add MODE_HIGHEST_ACCURACY_FLEXTIME to downsampled_storage by @volokluev in [#140](https://github.com/getsentry/sentry-protos/pull/140)
- feat(conduit): Add v1alpha streaming event proto by @IanWoodard in [#139](https://github.com/getsentry/sentry-protos/pull/139)
- chore(readme): Cleaning up the readme by @IanWoodard in [#137](https://github.com/getsentry/sentry-protos/pull/137)
- feat(cross-item-queries): Add trace item filters with type in trace item table and time series endpoints by @davidtsuk in [#136](https://github.com/getsentry/sentry-protos/pull/136)
- feat(eap): add BinaryFormula to AggregationComparisonFilter by @onewland in [#133](https://github.com/getsentry/sentry-protos/pull/133)
- feat(eap): Allow to pass a different retention for downsampled data by @phacops in [#135](https://github.com/getsentry/sentry-protos/pull/135)
- Clarify alternative to `FUNCTION_AVERAGE` by @thetruecpaul in [#134](https://github.com/getsentry/sentry-protos/pull/134)
- chore: upgrade protobuf dependency version by @kylemumma in [#132](https://github.com/getsentry/sentry-protos/pull/132)
- feat(replay): Add trace-item type for replay events by @cmanallen in [#129](https://github.com/getsentry/sentry-protos/pull/129)
- ref(rust): Update tonic to 0.13 by @Dav1dde in [#131](https://github.com/getsentry/sentry-protos/pull/131)
- feat(uptime): Add new `TraceItemType` for uptime results by @wedamija in [#130](https://github.com/getsentry/sentry-protos/pull/130)

## 0.2.0

### Various fixes & improvements

- feat: Generate Protobuf files for release (#127) by @phacops

## 0.1.75

### Various fixes & improvements

- feat(taskbroker): Add option to delay on retry (#126) by @john-z-yang

## 0.1.74

### Various fixes & improvements

- feat(storage-routing): HIGHEST_ACCURACY mode (#125) by @xurui-c
- chore: Remove deprecated taskworker protos (#124) by @markstory
- chore(taskbroker) Deprecate unused messages and grpc (#123) by @markstory

## 0.1.73

### Various fixes & improvements

- feat(eap): Add sample rates to the trace item schema as root fields (#122) by @phacops

## 0.1.72

### Various fixes & improvements

- feat(storage-routing): indicate if there is a higher accuracy tier (#121) by @xurui-c

## 0.1.71

### Various fixes & improvements

- feat(storage-routing): NORMAL mode (#120) by @xurui-c

## 0.1.70

### Various fixes & improvements

- feat: default value for formulas (#119) by @kylemumma

## 0.1.69

### Various fixes & improvements

- feat(taskworker): add optional delay to ktasks for real (#118) by @john-z-yang

## 0.1.68

### Various fixes & improvements

- feat(taskworker): add optional delay value to ktasks (#117) by @john-z-yang

## 0.1.67

### Various fixes & improvements

- feat(eap): Add schema for TraceItem (#113) by @phacops

## 0.1.66

### Various fixes & improvements

- Make trace_id a first class field in TraceItemDetails (#116) by @volokluev

## 0.1.65

### Various fixes & improvements

- fea(eap): add literals to expression and columns (#115) by @davidtsuk

## 0.1.64

### Various fixes & improvements

- feat(sampling-in-storage): api changes (#114) by @xurui-c

## 0.1.63

### Various fixes & improvements

- feat(smart-autocomplete): make api changes for smart autocomplete (#112) by @volokluev

## 0.1.62

### Various fixes & improvements

- feat: Add a "trace item details" endpoint to get everything for a single item (#111) by @colin-sentry

## 0.1.61

### Various fixes & improvements

- fix: bump tonic (#110) by @JoshFerge

## 0.1.60

### Various fixes & improvements

- feat(eap-api): supports conditional aggregations (#109) by @xurui-c

## 0.1.59

### Various fixes & improvements

- chore: add label to timeseries expression (#108) by @kylemumma

## 0.1.58

### Various fixes & improvements

- fix(eap): deprecate val_null field (#107) by @davidtsuk

## 0.1.57

### Various fixes & improvements

- feat: Add protos required for EndpointTraceItemStats endpoint (#101) by @shruthilayaj
- feat: formulas in timeseries and traceitemtable endpoints (#105) by @kylemumma

## 0.1.56

### Various fixes & improvements

- feat(eap): Add an is_null field for to AttributeValue (#104) by @davidtsuk

## 0.1.55

### Various fixes & improvements

- fix(eap-api): add sample count to DataPoint for time series (#103) by @xurui-c

## 0.1.54

### Various fixes & improvements

- add trace attributes (#102) by @davidtsuk

## 0.1.53

### Various fixes & improvements

- feat(eap-rpc): Add support for uptime check item type (#99) by @phacops
- chore: Update a comment in endpoint_trace_item_table.proto (#98) by @kylemumma

## 0.1.52

### Various fixes & improvements

- ref(taskbroker): Simplify task activation and retry state (#97) by @enochtangg

## 0.1.51

### Various fixes & improvements

- fix(eap-api): remove comment about deprecation (#96) by @xurui-c

## 0.1.50

### Various fixes & improvements

- fix(eap-api): add TYPE_DOUBLE (#95) by @xurui-c

## 0.1.49

### Various fixes & improvements

- chore: Refactor trace_item_name enum into trace_item_type, add log object (#94) by @colin-sentry

## 0.1.48

### Various fixes & improvements

- fix(eap-api): deprecate `TYPE_DOUBLE` in v1-alpha as well (#93) by @xurui-c

## 0.1.47

### Various fixes & improvements

- fix(eap-api): deprecate TYPE_DOUBLE (#92) by @xurui-c

## 0.1.46

### Various fixes & improvements

- fix(eap): Only allow compraison between aggregation and a double in post aggregation filter (#89) by @davidtsuk

## 0.1.45

### Various fixes & improvements

- c (#88) by @xurui-c

## 0.1.44

### Various fixes & improvements

- c (#87) by @xurui-c
- c (#86) by @xurui-c

## 0.1.43

### Various fixes & improvements

- feat(eap): Add a GetTrace endpoint (#80) by @phacops
- c (#85) by @xurui-c

## 0.1.42

### Various fixes & improvements

- c (#84) by @xurui-c
- feat(eap): Add aggregation filter (#81) by @davidtsuk
- feat(eap): Add more span name fields to the trace (#79) by @phacops
- feat: add ignore_case boolean to ComparisonFilter (#83) by @kylemumma
-  bug: cant commit to any branch locally (#82) by @kylemumma
- feat: no local commits to main branch (#77) by @kylemumma

## 0.1.41

### Various fixes & improvements

- feat(eap): Add a GetTraces endpoint (#71) by @phacops
- feat: add docs for TraceItemTable endpoint (#78) by @kylemumma
- feat: improve docs of AttributeValues and Timeseries endpoint (#76) by @kylemumma
- feat: improve documentation of TraceItemAttributeNames endpoint (#74) by @kylemumma
- feat: add ensure-protoc to makefile (#73) by @kylemumma
- chore: Update to buf-action (#72) by @markstory

## 0.1.40

### Various fixes & improvements

- Add default value to virtual column context (#70) by @davidtsuk

## 0.1.39

### Various fixes & improvements

- feat(taskbroker): Improve fetch_next (#69) by @enochtangg

## 0.1.38

### Various fixes & improvements

- add namespace parameter to get/set requests (#68) by @enochtangg
- ref(taskbroker) Add at_most_once flag to task activations (#66) by @evanh
- Use a reliability enum instead of boolean (#65) by @davidtsuk
- Add reliability to timeseries results (#64) by @davidtsuk
- feat: add p75 (#63) by @wmak
- feat(subscriptions): Create subscriptions uses timeseries request (#60) by @shruthilayaj
- feat: Run examples as tests and add tests for taskworker (#62) by @markstory
- feat(tasks): Add protos for the ConsumerService (#61) by @evanh
- feat(taskworker): Add processing deadline and expiration (#59) by @enochtangg
- feat(subscriptions): Adds protobuf for create table subscription endpoint (#58) by @edwardgou-sentry
- feat: TraceItemAttributeNames, add response metadata to Response, add page tokens (#57) by @kylemumma
- Use AttributeKey in TraceItemAttributeValuesRequest (#55) by @volokluev
- Add trace logging support to ResponseMeta (#54) by @nachivrn
- Set taskworker proto to v1 (#53) by @john-z-yang
- Add definitions for taskworker tasks (#52) by @john-z-yang
- Add QueryStats and QueryMetadata to TraceItemTableResponse (#51) by @nachivrn
- try to fix imports (#46) by @evanh
- add orderby, use enum for item name (#46) by @evanh
- add event filter to page token (#46) by @evanh
- add event filter to page token (#46) by @evanh
- Deprecate FUNCTION_AVERAGE (#50) by @volokluev
- fix filters (#46) by @evanh
- comment fixes (#46) by @evanh
- Cleanup (#49) by @markstory

_Plus 43 more_

## 0.1.22

### Various fixes & improvements

- chore(docs) Improve local development setup (#32) by @markstory
- allow building multiple versions (#31) by @volokluev
- Drop even more files (#29) by @corps
- More filtering (#29) by @corps
- Improving vendor by filtering unittest files (#29) by @corps
- Adds seer summary endpoints (#30) by @corps
- Support vendored google protobuf sources. Generated files are distributed with protobuf libraries, so they do not need to be built even if they are referenced. (#29) by @corps
- add value substring (#25) by @volokluev
- save request_common.proto (#25) by @volokluev
- move trace item name to meta, add enum (#25) by @volokluev
- add trace_item_name to payload (#25) by @volokluev
- separate value types in endpoint (#25) by @volokluev
- pluralize virtual column contexts (#24) by @volokluev
- Create CODEOWNERS (a4a5b3fb) by @volokluev
- Revert "chore: add an experimental flag to spansamples endpoint to use subquery" (#22) by @colin-sentry
- Make release instructions more clear (01faca9c) by @volokluev
- release: 0.1.20 (6b40d796) by @getsentry-bot
- chore: add an experimental flag to spansamples endpoint to use subquery (#20) by @colin-sentry

## 0.1.20

- No documented changes.

## 0.1.19

### Various fixes & improvements

- We don't need a post-release script anymore (199e4673)

## 0.1.18

### Various fixes & improvements

- Restore top-level cargo.toml (de9ae122)
- Rename variable (#19) by @markstory
- Remove release commits. (#19) by @markstory
- Update build tooling for rust client to use build.rs (#19) by @markstory
- Remove workspace cargo.toml (#19) by @markstory
- Cleanup generated rust code (08744b64)

## 0.1.16

### Various fixes & improvements

- regenerate rust bindings (df1d3142)
- feat(eap): add a snuba tags list endpoint (#17) by @colin-sentry
- Cleanup generated rust code (af63599f)

## 0.1.15

### Various fixes & improvements

- regenerate rust bindings (258607eb)
- derp (#16) by @colin-sentry
- Cleanup generated rust code (0945af1b)

## 0.1.14

### Various fixes & improvements

- regenerate rust bindings (921c09d2)
- Fix comparison type (#15) by @colin-sentry
- fix comment (#15) by @colin-sentry
- More changes to snuba RPC (#15) by @colin-sentry
- Cleanup generated rust code (d31957f9)

## 0.1.13

### Various fixes & improvements

- regenerate rust bindings (466e747d)
- Refactor the snuba RPC protos (#14) by @colin-sentry
- Simplify (#13) by @markstory
- Switch back to tonic_build (#13) by @markstory
- Add progress output and update Cargo.lock (#13) by @markstory
- Use prost_build instead (#13) by @markstory
- Include version packages based on proto files (#13) by @markstory
- Add codegen steps and buf lint to CI (#12) by @markstory
- Cleanup generated rust code (fefaa088)

## 0.1.12

### Various fixes & improvements

- regenerate rust bindings (1e6ccac9)
- Include Cargo.lock in generated code commit (99ad22e0)
- Fix mistakes (02776dd8)
- Cleanup generated rust code (829ff721)
- Add postrelease script for cleaning up rust packages (8d6ad00b) by @markstory

## 0.1.11

### Various fixes & improvements

- regenerate rust bindings (f6660e65)
- Remove file from package root (df3989be) by @markstory
- Don't use build.rs (c6c97658) by @markstory
- Remove generated rust code from last release attempt (6dcef8c2) by @markstory

## 0.1.10

### Various fixes & improvements

- regenerate rust bindings (91937914)
- Try a different approach to getting a local commit (a7b9806b) by @markstory
- Try commiting rust code before preparing release (74066c39) by @markstory
- Allow generated rust code to be commited (6b9573bb) by @markstory
- craft wants no modified files (3e3c2d7d) by @markstory
- Take a different approach with generating rust code (5b9c41dc) by @markstory
- Expand pre-release script to generate code for rust (bbb642d5) by @markstory

## 0.1.7

### Various fixes & improvements

- Update bump-version to adjust version in Cargo.toml as well. (8ed95317) by @markstory

## 0.1.6

### Various fixes & improvements

- Add metadata that crates.io wants (b61dad90) by @markstory
- Add craft target for crates and toplevel Cargo.toml (ef9dcc19) by @markstory

## 0.1.4

### Various fixes & improvements

- Reorder craft publishing to put github first so I can debug it. (99896f52) by @markstory
- Strip trailing newlines (d675a8d4) by @markstory
- Debugging parse error that shows up in gha but not locally (fe6826ec) by @markstory
- Bump proto version in pyproject as well (#11) by @colin-sentry
- Move things around (#9) by @colin-sentry
- Add request meta (#9) by @colin-sentry
- Add snuba protobuf files (#9) by @colin-sentry
- Protobuf v5 (#10) by @colin-sentry
- Remove intellij files (#8) by @colin-sentry
- Revert changes to rust/lib.rs (#7) by @markstory
- Move js2proto tool into directories that work better with pip install (#7) by @markstory
- Make js2proto more standalone (#7) by @markstory
- Update paths and fix typos (#7) by @markstory
- Document how to do unstable packages (#7) by @markstory
- Move buf configuration file (#7) by @markstory
- Rough in the readme more (#7) by @markstory
- Remove protos from previous location (#7) by @markstory
- Add clean target for rust bindings (#7) by @markstory
- Move protos to the top level (#7) by @markstory
- Clean up python packaging flow (09e49147) by @markstory
- Add license file to generated python code package (d6608241) by @markstory
- Add FSL license (769def88) by @markstory
- add a clean target for python and update dist path (4c8116bd) by @markstory
- Include version number into generated python lib (10c3ce01) by @markstory

_Plus 19 more_

