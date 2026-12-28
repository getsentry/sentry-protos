from datetime import datetime

from google.protobuf.timestamp_pb2 import Timestamp
from sentry_protos.snuba.v1.endpoint_time_series_pb2 import (
    DataPoint,
    TimeSeries,
    TimeSeriesRequest,
    TimeSeriesResponse,
    Expression,
)
from sentry_protos.snuba.v1.endpoint_trace_item_attributes_pb2 import (
    TraceItemAttributeNamesRequest,
    TraceItemAttributeNamesResponse,
    TraceItemAttributeValuesRequest,
    TraceItemAttributeValuesResponse,
)
from sentry_protos.snuba.v1.endpoint_trace_item_table_pb2 import (
    AggregationComparisonFilter,
    AggregationFilter,
    Column,
    TraceItemColumnValues,
    TraceItemTableRequest,
    TraceItemTableResponse,
)
from sentry_protos.snuba.v1.endpoint_find_traces_pb2 import (
    FindTracesRequest,
    FindTracesResponse,
    TraceResponse,
    TraceOrderBy,
)
from sentry_protos.snuba.v1.endpoint_create_subscription_pb2 import (
    CreateSubscriptionRequest,
    CreateSubscriptionResponse,
)
from sentry_protos.snuba.v1.endpoint_trace_item_table_subscription_pb2 import (
    CreateTraceItemTableSubscriptionRequest,
    CreateTraceItemTableSubscriptionResponse,
)
from sentry_protos.snuba.v1.request_common_pb2 import (
    RequestMeta,
    PageToken,
    JoinAggregationComparisonFilter,
    JoinAggregationFilter,
    TraceItemFilterWithType,
    TraceItemType,
    TraceItemName
)
from sentry_protos.snuba.v1.endpoint_find_traces_pb2 import (
    TraceFilter,
    EventFilter,
    AndTraceFilter,
    OrTraceFilter,
)

from sentry_protos.snuba.v1.trace_item_filter_pb2 import (
    TraceItemFilter,
    ComparisonFilter,
    ExistsFilter,
    AndFilter,
    OrFilter,
)
from sentry_protos.snuba.v1.trace_item_attribute_pb2 import (
    AttributeAggregation,
    AttributeKey,
    AttributeKeyExpression,
    AttributeValue,
    ExtrapolationMode,
    Function,
)
from sentry_protos.snuba.v1.attribute_conditional_aggregation_pb2 import (
    AttributeConditionalAggregation,
)
from sentry_protos.snuba.v1.formula_pb2 import Literal
from sentry_protos.snuba.v1.endpoint_trace_item_stats_pb2 import (
    TraceItemStatsRequest,
    TraceItemStatsResponse,
    AttributeDistribution,
    AttributeDistributions,
    TraceItemStatsResult,
    AttributeDistributionsRequest,
    StatsType,
)

from sentry_protos.snuba.v1.endpoint_trace_item_details_pb2 import (
    TraceItemDetailsRequest,
    TraceItemDetailsAttribute,
    TraceItemDetailsResponse,
)

from sentry_protos.snuba.v1.endpoint_trace_items_pb2 import (
    ExportTraceItemsRequest,
    ExportTraceItemsResponse,
)

from sentry_protos.snuba.v1.trace_item_pb2 import (
    TraceItem,
    AnyValue,
)

COMMON_META = RequestMeta(
    project_ids=[1, 2, 3],
    organization_id=1,
    cogs_category="something",
    referrer="something",
    start_timestamp=Timestamp(seconds=int(datetime(2024, 4, 20, 16, 20).timestamp())),
    end_timestamp=Timestamp(seconds=int(datetime(2024, 4, 20, 17, 20).timestamp())),
    trace_item_type=TraceItemType.TRACE_ITEM_TYPE_SPAN,
)


def test_example_time_series():
    TimeSeriesRequest(
        meta=COMMON_META,
        expressions=[
            Expression(
                aggregation=AttributeAggregation(
                    aggregate=Function.FUNCTION_AVG,
                    key=AttributeKey(type=AttributeKey.TYPE_DOUBLE, name="sentry.duration"),
                    label="p50",
                ),
                label="p50",
            ),
            Expression(
                aggregation=AttributeAggregation(
                    aggregate=Function.FUNCTION_P95,
                    key=AttributeKey(type=AttributeKey.TYPE_DOUBLE, name="sentry.duration"),
                    label="p90",
                ),
                label="p90",
            ),
            Expression(
                formula=Expression.BinaryFormula(
                    op=Expression.BinaryFormula.OP_DIVIDE,
                    left=Expression(
                        aggregation=AttributeAggregation(
                            aggregate=Function.FUNCTION_AVG,
                            key=AttributeKey(type=AttributeKey.TYPE_DOUBLE, name="sentry.duration"),
                            label="p50",
                        ),
                        label="p50",
                    ),
                    right=Expression(
                        aggregation=AttributeAggregation(
                            aggregate=Function.FUNCTION_P95,
                            key=AttributeKey(type=AttributeKey.TYPE_DOUBLE, name="sentry.duration"),
                            label="p90",
                        ),
                        label="p90",
                    ),
                    default_value_double=1.0,
                ),
                label="p50 / p90"
            ),
            Expression(
                literal=Literal(val_double=1.0),
                label="constant",
            ),
        ],
        granularity_secs=60,
        group_by=[
            AttributeKey(type=AttributeKey.TYPE_STRING, name="endpoint_name"),
            AttributeKey(type=AttributeKey.TYPE_STRING, name="consumer_group"),
        ],
    )

    TimeSeriesResponse(
        result_timeseries=[
            TimeSeries(
                label="p50",
                group_by_attributes={
                    "endpoint_name": "/v1/rpc",
                    "consumer_group": "snuba_outcomes_consumer",
                },
                buckets=[COMMON_META.start_timestamp for _ in range(60)],
                data_points=[DataPoint(data=42) for _ in range(60)],
                num_events=1337,
                avg_sampling_rate=0.1,
            ),
            TimeSeries(
                label="p50",
                group_by_attributes={
                    "endpoint_name": "/v2/rpc",
                    "consumer_group": "snuba_outcomes_consumer",
                },
                buckets=[COMMON_META.start_timestamp for _ in range(60)],
                data_points=[DataPoint(data=42) for _ in range(60)],
                num_events=1337,
                avg_sampling_rate=0.1,
            ),
            TimeSeries(
                label="p90",
                group_by_attributes={
                    "endpoint_name": "/v1/rpc",
                    "consumer_group": "snuba_outcomes_consumer",
                },
                buckets=[COMMON_META.start_timestamp for _ in range(60)],
                data_points=[DataPoint(data=42) for _ in range(60)],
                num_events=1337,
                avg_sampling_rate=0.1,
            ),
            TimeSeries(
                label="p90",
                group_by_attributes={
                    "endpoint_name": "/v2/rpc",
                    "consumer_group": "snuba_outcomes_consumer",
                },
                buckets=[COMMON_META.start_timestamp for _ in range(60)],
                data_points=[DataPoint(data=42) for _ in range(60)],
                num_events=1337,
                avg_sampling_rate=0.1,
            ),
        ]
    )


def test_example_table() -> None:
    TraceItemTableRequest(
        meta=COMMON_META,
        columns=[
            Column(
                key=AttributeKey(
                    type=AttributeKey.TYPE_STRING, name="sentry.span_name"
                ),
                label="span_name",
            ),
            Column(
                key=AttributeKey(type=AttributeKey.TYPE_DOUBLE, name="sentry.duration"),
                label="duration",
            ),
        ],
        filter=TraceItemFilter(
            or_filter=OrFilter(
                filters=[
                    TraceItemFilter(
                        comparison_filter=ComparisonFilter(
                            key=AttributeKey(
                                type=AttributeKey.TYPE_STRING,
                                name="eap.measurement",
                            ),
                            op=ComparisonFilter.OP_LESS_THAN_OR_EQUALS,
                            value=AttributeValue(val_double=101),
                        ),
                    ),
                    TraceItemFilter(
                        comparison_filter=ComparisonFilter(
                            key=AttributeKey(
                                type=AttributeKey.TYPE_STRING,
                                name="eap.measurement",
                            ),
                            op=ComparisonFilter.OP_GREATER_THAN,
                            value=AttributeValue(val_double=999),
                        ),
                    ),
                ]
            )
        ),
        order_by=[
            TraceItemTableRequest.OrderBy(
                column=Column(
                    key=AttributeKey(
                        type=AttributeKey.TYPE_DOUBLE, name="sentry.duration"
                    )
                )
            )
        ],
        limit=100,
    )

    TraceItemTableResponse(
        column_values=[
            TraceItemColumnValues(
                attribute_name="span_name",
                results=[AttributeValue(val_str="xyz"), AttributeValue(val_str="abc")],
            ),
            TraceItemColumnValues(
                attribute_name="duration",
                results=[AttributeValue(val_double=4.2), AttributeValue(val_double=6.9)],
            ),
        ],
        page_token=PageToken(
            filter_offset=TraceItemFilter(
                comparison_filter=ComparisonFilter(
                    key=AttributeKey(
                        type=AttributeKey.TYPE_DOUBLE, name="sentry.duration"
                    ),
                    op=ComparisonFilter.OP_GREATER_THAN_OR_EQUALS,
                    value=AttributeValue(val_double=6.9),
                )
            )
        ),
    )


def test_example_table_with_aggregations() -> None:
    TraceItemTableRequest(
        meta=COMMON_META,
        columns=[
            Column(
                key=AttributeKey(
                    type=AttributeKey.TYPE_STRING, name="sentry.span_name"
                ),
                label="span_name",
            ),
            Column(
                aggregation=AttributeAggregation(
                    aggregate=Function.FUNCTION_P95,
                    key=AttributeKey(
                        type=AttributeKey.TYPE_DOUBLE, name="sentry.duration"
                    ),
                ),
                label="duration_p95",
            ),
        ],
        filter=TraceItemFilter(
            or_filter=OrFilter(
                filters=[
                    TraceItemFilter(
                        comparison_filter=ComparisonFilter(
                            key=AttributeKey(
                                type=AttributeKey.TYPE_STRING,
                                name="eap.measurement",
                            ),
                            op=ComparisonFilter.OP_LESS_THAN_OR_EQUALS,
                            value=AttributeValue(val_double=101),
                        ),
                    ),
                    TraceItemFilter(
                        comparison_filter=ComparisonFilter(
                            key=AttributeKey(
                                type=AttributeKey.TYPE_STRING,
                                name="eap.measurement",
                            ),
                            op=ComparisonFilter.OP_GREATER_THAN,
                            value=AttributeValue(val_double=999),
                        ),
                    ),
                ]
            )
        ),
        order_by=[TraceItemTableRequest.OrderBy(column=Column(label="duration_p95"))],
        limit=2,
    )

    TraceItemTableResponse(
        column_values=[
            TraceItemColumnValues(
                attribute_name="span_name",
                results=[AttributeValue(val_str="xyz"), AttributeValue(val_str="abc")],
            ),
            TraceItemColumnValues(
                attribute_name="duration_p95",
                results=[AttributeValue(val_double=4.2), AttributeValue(val_double=6.9)],
            ),
        ],
        page_token=PageToken(
            offset=2
        ),  # if we're ordering by aggregate values, we can't paginate by anything except offset
    )

def test_example_table_with_aggregation_filter() -> None:
    TraceItemTableRequest(
        meta=COMMON_META,
        columns=[
            Column(
                key=AttributeKey(
                    type=AttributeKey.TYPE_STRING, name="sentry.browser.name"
                ),
                label="browser_name",
            ),
            Column(
                aggregation=AttributeAggregation(
                    aggregate=Function.FUNCTION_AVG,
                    key=AttributeKey(
                        type=AttributeKey.TYPE_DOUBLE, name="sentry.duration"
                    ),
                    extrapolation_mode=ExtrapolationMode.EXTRAPOLATION_MODE_NONE,
                ),
                label="duration_avg",
            ),
        ],
        order_by=[TraceItemTableRequest.OrderBy(column=Column(label="duration_avg"))],
        aggregation_filter=AggregationFilter(
            comparison_filter=AggregationComparisonFilter(
                aggregation=AttributeAggregation(
                    aggregate=Function.FUNCTION_COUNT,
                    key=AttributeKey(
                        type=AttributeKey.TYPE_DOUBLE, name="sentry.duration"
                    ),
                    extrapolation_mode=ExtrapolationMode.EXTRAPOLATION_MODE_SAMPLE_WEIGHTED,
                ),
                op=AggregationComparisonFilter.OP_GREATER_THAN,
                val=100,
            ),
        ),
        limit=2,
    )
    TraceItemTableResponse(
        column_values=[
            TraceItemColumnValues(
                attribute_name="browser_name",
                results=[AttributeValue(val_str="xyz"), AttributeValue(val_str="abc")],
            ),
            TraceItemColumnValues(
                attribute_name="duration_avg",
                results=[AttributeValue(val_float=4.2), AttributeValue(val_float=6.9)],
            ),
        ],
        page_token=PageToken(
            offset=2
        ),
    )


def test_trace_item_details() -> None:
    TraceItemDetailsRequest(
        meta=COMMON_META,
        item_id='1234567812345678aabbccddeeff',
        filter=TraceItemFilter(
            comparison_filter=ComparisonFilter(
                key=AttributeKey(
                    type=AttributeKey.TYPE_STRING,
                    name="eap.measurement",
                ),
                op=ComparisonFilter.OP_LESS_THAN_OR_EQUALS,
                value=AttributeValue(val_double=101),
            )
        )
    )

    TraceItemDetailsResponse(
        attributes=[
            TraceItemDetailsAttribute(
                name="sentry.db.operation",
                value=AttributeValue(val_str="database_query")
            )
        ]
    )


def test_trace_item_details_with_routing_hint() -> None:
    table_response = TraceItemTableResponse(
        column_values=[
            TraceItemColumnValues(
                attribute_name="sentry.item_id",
                results=[AttributeValue(val_str="1234567812345678aabbccddeeff")],
            ),
        ],
        routing_hint="eyJ2IjogMSwgInRpZXIiOiA4LCAidHMiOiAxNzg5NDk5MDc5fQ==",
    )

    TraceItemDetailsRequest(
        meta=COMMON_META,
        item_id="1234567812345678aabbccddeeff",
        trace_id="3a4b7f2e-9c1d-4e5f-8a6b-2c3d4e5f6a7b",
        routing_hint=table_response.routing_hint,
    )

def test_export_trace_items() -> None:
    # Filter clause is optional
    ExportTraceItemsRequest(
        meta=COMMON_META,
        page_token=PageToken(
            filter_offset=TraceItemFilter(
                comparison_filter=ComparisonFilter(
                    key=AttributeKey(
                        type=AttributeKey.TYPE_DOUBLE, name="sentry.duration"
                    ),
                    op=ComparisonFilter.OP_GREATER_THAN_OR_EQUALS,
                    value=AttributeValue(val_double=6.9),
                )
            )
        ),
        limit=100,
    )

    # Filter clause is parsed properly
    ExportTraceItemsRequest(
        meta=COMMON_META,
        page_token=PageToken(
            filter_offset=TraceItemFilter(
                comparison_filter=ComparisonFilter(
                    key=AttributeKey(
                        type=AttributeKey.TYPE_DOUBLE, name="sentry.duration"
                    ),
                    op=ComparisonFilter.OP_GREATER_THAN_OR_EQUALS,
                    value=AttributeValue(val_double=6.9),
                )
            )
        ),
        limit=100,
        filter=TraceItemFilter(
            comparison_filter=ComparisonFilter(
                key=AttributeKey(
                    type=AttributeKey.TYPE_STRING,
                    name="sentry.span_name",
                ),
                op=ComparisonFilter.OP_EQUALS,
                value=AttributeValue(val_str="database_query"),
            ),
        ),
    )

    ExportTraceItemsResponse(
        trace_items=[
            TraceItem(
                organization_id=1,
                project_id=1,
                trace_id="1234567890abcdef",
                item_id=b"1234567812345678",
                item_type=TraceItemType.TRACE_ITEM_TYPE_SPAN,
                timestamp=COMMON_META.start_timestamp,
                attributes={
                    "sentry.span_name": AnyValue(string_value="database_query"),
                    "sentry.duration": AnyValue(double_value=7.2),
                },
                client_sample_rate=1.0,
                server_sample_rate=0.1,
            ),
        ],
        page_token=PageToken(
            filter_offset=TraceItemFilter(
                comparison_filter=ComparisonFilter(
                    key=AttributeKey(
                        type=AttributeKey.TYPE_DOUBLE, name="sentry.duration"
                    ),
                    op=ComparisonFilter.OP_GREATER_THAN_OR_EQUALS,
                    value=AttributeValue(val_double=6.9),
                )
            )
        ),
    )


def test_example_find_traces() -> None:
    # Find traces that contain a span event with a `span_name` of "database_query"
    FindTracesRequest(
        meta=COMMON_META,
        filter=TraceFilter(
            event_filter=EventFilter(
                trace_item_name=TraceItemName.TRACE_ITEM_NAME_EAP_SPANS,
                filter=TraceItemFilter(
                    comparison_filter=ComparisonFilter(
                        key=AttributeKey(
                            type=AttributeKey.TYPE_STRING,
                            name="sentry.span_name",
                        ),
                        op=ComparisonFilter.OP_EQUALS,
                        value=AttributeValue(val_str="database_query"),
                    ),
                ),
            ),
        ),
        order_by=TraceOrderBy.TRACE_ORDER_BY_END_TIME,
    )

    # Find traces with a single span event with a `span_name` of "database_query"
    # and a `transaction_name` of "GET /v1/rpc"
    FindTracesRequest(
        meta=COMMON_META,
        filter=TraceFilter(
            event_filter=EventFilter(
                trace_item_name=TraceItemName.TRACE_ITEM_NAME_EAP_SPANS,
                filter=TraceItemFilter(
                    and_filter=AndFilter(
                        filters=[
                            TraceItemFilter(
                                comparison_filter=ComparisonFilter(
                                    key=AttributeKey(
                                        type=AttributeKey.TYPE_STRING,
                                        name="sentry.span_name",
                                    ),
                                    op=ComparisonFilter.OP_EQUALS,
                                    value=AttributeValue(val_str="database_query"),
                                ),
                            ),
                            TraceItemFilter(
                                comparison_filter=ComparisonFilter(
                                    key=AttributeKey(
                                        type=AttributeKey.TYPE_STRING,
                                        name="sentry.transaction_name",
                                    ),
                                    op=ComparisonFilter.OP_EQUALS,
                                    value=AttributeValue(val_str="GET /v1/rpc"),
                                ),
                            )
                        ]
                    ),
                ),
            ),
        ),
        order_by=TraceOrderBy.TRACE_ORDER_BY_TRACE_DURATION,
    )

    # Find traces that contain two events: a span with a `span_name` of
    # "database_query" and an error with a `group_id` of "1123"
    FindTracesRequest(
        meta=COMMON_META,
        filter=TraceFilter(
            and_filter=AndTraceFilter(
                filters=[
                    TraceFilter(
                        event_filter=EventFilter(
                            trace_item_name=TraceItemName.TRACE_ITEM_NAME_EAP_SPANS,
                            filter=TraceItemFilter(
                                comparison_filter=ComparisonFilter(
                                    key=AttributeKey(
                                        type=AttributeKey.TYPE_STRING,
                                        name="sentry.span_name",
                                    ),
                                    op=ComparisonFilter.OP_EQUALS,
                                    value=AttributeValue(val_str="database_query"),
                                ),
                            ),
                        ),
                    ),
                    TraceFilter(
                        event_filter=EventFilter(
                            trace_item_name=TraceItemName.TRACE_ITEM_NAME_EAP_ERRORS,
                            filter=TraceItemFilter(
                                comparison_filter=ComparisonFilter(
                                    key=AttributeKey(
                                        type=AttributeKey.TYPE_STRING,
                                        name="group_id",
                                    ),
                                    op=ComparisonFilter.OP_EQUALS,
                                    value=AttributeValue(val_str="1123"),
                                ),
                            ),
                        ),
                    ),
                ],
            ),
        ),
    )

    # Find traces that contain at least one of: a span with a `span_name` of
    # "database_query" and an error with a `group_id` of "1123"
    FindTracesRequest(
        meta=COMMON_META,
        filter=TraceFilter(
            or_filter=OrTraceFilter(
                filters=[
                    TraceFilter(
                        event_filter=EventFilter(
                            trace_item_name=TraceItemName.TRACE_ITEM_NAME_EAP_SPANS,
                            filter=TraceItemFilter(
                                comparison_filter=ComparisonFilter(
                                    key=AttributeKey(
                                        type=AttributeKey.TYPE_STRING,
                                        name="sentry.span_name",
                                    ),
                                    op=ComparisonFilter.OP_EQUALS,
                                    value=AttributeValue(val_str="database_query"),
                                ),
                            ),
                        ),
                    ),
                    TraceFilter(
                        event_filter=EventFilter(
                            trace_item_name=TraceItemName.TRACE_ITEM_NAME_EAP_ERRORS,
                            filter=TraceItemFilter(
                                comparison_filter=ComparisonFilter(
                                    key=AttributeKey(
                                        type=AttributeKey.TYPE_STRING,
                                        name="group_id",
                                    ),
                                    op=ComparisonFilter.OP_EQUALS,
                                    value=AttributeValue(val_str="1123"),
                                ),
                            ),
                        ),
                    ),
                ],
            ),
        ),
    )

    FindTracesResponse(
        traces=[
            TraceResponse(
                trace_id="1234567890abcdef",
                start_timestamp=Timestamp(
                    seconds=int(datetime(2024, 4, 20, 16, 20).timestamp())
                ),
                end_timestamp=Timestamp(
                    seconds=int(datetime(2024, 4, 20, 17, 20).timestamp())
                ),
            ),
            TraceResponse(
                trace_id="fedcba0987654321",
                start_timestamp=Timestamp(
                    seconds=int(datetime(2024, 4, 20, 16, 20).timestamp())
                ),
                end_timestamp=Timestamp(
                    seconds=int(datetime(2024, 4, 20, 17, 20).timestamp())
                ),
            ),
        ],
    )

def test_example_create_trace_item_table_subscription() -> None:
    CreateTraceItemTableSubscriptionRequest(
        table_request=TraceItemTableRequest(
            meta=COMMON_META,
            columns=[
                Column(
                    aggregation=AttributeAggregation(
                        aggregate=Function.FUNCTION_COUNT,
                        key=AttributeKey(
                            type=AttributeKey.TYPE_INT, name="span.duration"
                        ),
                    ),
                ),
            ],
            filter=TraceItemFilter(
                comparison_filter=ComparisonFilter(
                    key=AttributeKey(
                        type=AttributeKey.TYPE_STRING,
                        name="span.op",
                    ),
                    op=ComparisonFilter.OP_EQUALS,
                    value=AttributeValue(val_str="http.client"),
                ),
            ),
        ),
        project_id=1,
        time_window=3600,
        resolution=180,
    )

    CreateTraceItemTableSubscriptionResponse(
        subscription_id="123",
    )

def test_example_create_subscription() -> None:
    CreateSubscriptionRequest(
        time_series_request=TimeSeriesRequest(
            meta=COMMON_META,
            aggregations=[
                AttributeAggregation(
                    aggregate=Function.FUNCTION_COUNT,
                    key=AttributeKey(type=AttributeKey.TYPE_INT, name="span.duration"),
                ),
            ],
            filter=TraceItemFilter(
                comparison_filter=ComparisonFilter(
                    key=AttributeKey(
                        type=AttributeKey.TYPE_STRING,
                        name="span.op",
                    ),
                    op=ComparisonFilter.OP_EQUALS,
                    value=AttributeValue(val_str="http.client"),
                ),
            ),
            granularity_secs=3600,
        ),
        time_window_secs=3600,
        resolution_secs=180,
    )

    CreateSubscriptionResponse(
        subscription_id="123",
    )


def test_example_trace_item_stats_request() -> None:
    TraceItemStatsRequest(
       filter=TraceItemFilter(
            comparison_filter=ComparisonFilter(
                key=AttributeKey(
                    type=AttributeKey.TYPE_STRING,
                    name="eap.measurement",
                ),
                op=ComparisonFilter.OP_GREATER_THAN,
                value=AttributeValue(val_double=999),
            ),
        ),
        meta=COMMON_META,
        stats_types=[StatsType(
                    attribute_distributions=AttributeDistributionsRequest(
                        max_buckets=10, max_attributes=100
                    )
                )],
    )

    TraceItemStatsResponse(
        results=[
            TraceItemStatsResult(attribute_distributions=AttributeDistributions(
                attributes=[
                    AttributeDistribution(
                        attribute_name="eap.string.attr",
                        buckets=[
                            AttributeDistribution.Bucket(label="0", value=40),
                            AttributeDistribution.Bucket(label="1", value=40),
                            AttributeDistribution.Bucket(label="2", value=40),
                        ],
                    ),
                    AttributeDistribution(
                        attribute_name="server.name",
                        buckets=[
                            AttributeDistribution.Bucket(label="production-canary-49da29592f-42rhd", value=66.0),
                            AttributeDistribution.Bucket(label="production-ebbfd4432-drd8d", value=50.0),
                            AttributeDistribution.Bucket(label="production-d817329ff-hb5pk", value=40.0),
                        ],
                    ),
                ]
            ))
        ]
    )


def test_example_attribute_names_request() -> None:
    request = TraceItemAttributeNamesRequest(
        meta=COMMON_META,
        limit=100,
        type=AttributeKey.Type.TYPE_STRING,
        value_substring_match="a",
        # find attributes which also have `span.op` and `http.client`
        intersecting_attributes_filter=TraceItemFilter(
            comparison_filter=ComparisonFilter(
                    key=AttributeKey(
                        type=AttributeKey.TYPE_STRING,
                        name="span.op",
                    ),
                    op=ComparisonFilter.OP_EQUALS,
                    value=AttributeValue(val_str="http.client"),
                ),
        )
    )

    response = TraceItemAttributeNamesResponse(
        attributes=[TraceItemAttributeNamesResponse.Attribute(name="foo", type=AttributeKey.Type.TYPE_STRING)]
    )


def test_example_attribute_names_request_ordered_by_count() -> None:
    # Opt in to ordering attribute names by how frequently they occur,
    # most common first. Leaving `order_by` unset preserves the default
    # alphabetical (ascending) ordering.
    request = TraceItemAttributeNamesRequest(
        meta=COMMON_META,
        limit=100,
        type=AttributeKey.Type.TYPE_STRING,
        order_by=TraceItemAttributeNamesRequest.OrderBy(
            column=TraceItemAttributeNamesRequest.OrderBy.COLUMN_COUNT,
            descending=True,
        ),
    )

    # when ordering by count, the response can include the per-attribute count
    response = TraceItemAttributeNamesResponse(
        attributes=[
            TraceItemAttributeNamesResponse.Attribute(
                name="foo", type=AttributeKey.Type.TYPE_STRING, count=42
            )
        ]
    )
    assert response.attributes[0].HasField("count")
    assert response.attributes[0].count == 42


def test_example_attribute_values_request_ordered_by_count() -> None:
    # Opt in to ordering attribute values by how frequently they occur,
    # most common first. Leaving `order_by` unset preserves the default
    # alphabetical (ascending) ordering.
    request = TraceItemAttributeValuesRequest(
        meta=COMMON_META,
        key=AttributeKey(type=AttributeKey.TYPE_STRING, name="sentry.browser.name"),
        limit=100,
        order_by=TraceItemAttributeValuesRequest.OrderBy(
            column=TraceItemAttributeValuesRequest.OrderBy.COLUMN_COUNT,
            descending=True,
        ),
    )

    # the values response already returns counts aligned with values
    response = TraceItemAttributeValuesResponse(
        values=["chrome", "safari"],
        counts=[100, 25],
    )
    assert list(response.values) == ["chrome", "safari"]
    assert list(response.counts) == [100, 25]


def test_example_attribute_names_request_natural_sort() -> None:
    # Opt in to natural ordering of attribute names so that alphanumeric names
    # are sorted by the numeric value of their embedded digits (e.g. "item2"
    # before "item10") rather than lexicographically. Leaving `sort` unset (or
    # using SORT_DEFAULT) preserves the historical lexicographic ordering.
    request = TraceItemAttributeNamesRequest(
        meta=COMMON_META,
        limit=100,
        type=AttributeKey.Type.TYPE_STRING,
        order_by=TraceItemAttributeNamesRequest.OrderBy(
            column=TraceItemAttributeNamesRequest.OrderBy.COLUMN_NAME,
            sort=TraceItemAttributeNamesRequest.OrderBy.SORT_NATURAL,
        ),
    )

    assert (
        request.order_by.sort
        == TraceItemAttributeNamesRequest.OrderBy.SORT_NATURAL
    )
    # the field round-trips through serialization
    roundtripped = TraceItemAttributeNamesRequest()
    roundtripped.ParseFromString(request.SerializeToString())
    assert (
        roundtripped.order_by.sort
        == TraceItemAttributeNamesRequest.OrderBy.SORT_NATURAL
    )


def test_example_attribute_values_request_natural_sort() -> None:
    # Opt in to natural ordering of attribute values so that alphanumeric values
    # are sorted by the numeric value of their embedded digits (e.g. "v2" before
    # "v10") rather than lexicographically. Leaving `sort` unset (or using
    # SORT_DEFAULT) preserves the historical lexicographic ordering.
    request = TraceItemAttributeValuesRequest(
        meta=COMMON_META,
        key=AttributeKey(type=AttributeKey.TYPE_STRING, name="sentry.release"),
        limit=100,
        order_by=TraceItemAttributeValuesRequest.OrderBy(
            column=TraceItemAttributeValuesRequest.OrderBy.COLUMN_VALUE,
            sort=TraceItemAttributeValuesRequest.OrderBy.SORT_NATURAL,
        ),
    )

    assert (
        request.order_by.sort
        == TraceItemAttributeValuesRequest.OrderBy.SORT_NATURAL
    )
    # the field round-trips through serialization
    roundtripped = TraceItemAttributeValuesRequest()
    roundtripped.ParseFromString(request.SerializeToString())
    assert (
        roundtripped.order_by.sort
        == TraceItemAttributeValuesRequest.OrderBy.SORT_NATURAL
    )


def test_example_attribute_names_request_semver_sort() -> None:
    # Opt in to semantic-version ordering of attribute names so that version-like
    # names are sorted by semantic version (e.g. "1.9.0" before "1.10.0") rather
    # than lexicographically. Leaving `sort` unset (or using SORT_DEFAULT)
    # preserves the historical lexicographic ordering.
    request = TraceItemAttributeNamesRequest(
        meta=COMMON_META,
        limit=100,
        type=AttributeKey.Type.TYPE_STRING,
        order_by=TraceItemAttributeNamesRequest.OrderBy(
            column=TraceItemAttributeNamesRequest.OrderBy.COLUMN_NAME,
            sort=TraceItemAttributeNamesRequest.OrderBy.SORT_SEMVER,
        ),
    )

    assert (
        request.order_by.sort
        == TraceItemAttributeNamesRequest.OrderBy.SORT_SEMVER
    )
    # the field round-trips through serialization
    roundtripped = TraceItemAttributeNamesRequest()
    roundtripped.ParseFromString(request.SerializeToString())
    assert (
        roundtripped.order_by.sort
        == TraceItemAttributeNamesRequest.OrderBy.SORT_SEMVER
    )


def test_example_attribute_values_request_semver_sort() -> None:
    # Opt in to semantic-version ordering of attribute values so that version-like
    # values are sorted by semantic version (e.g. "1.9.0" before "1.10.0") rather
    # than lexicographically. Leaving `sort` unset (or using SORT_DEFAULT)
    # preserves the historical lexicographic ordering.
    request = TraceItemAttributeValuesRequest(
        meta=COMMON_META,
        key=AttributeKey(type=AttributeKey.TYPE_STRING, name="sentry.release"),
        limit=100,
        order_by=TraceItemAttributeValuesRequest.OrderBy(
            column=TraceItemAttributeValuesRequest.OrderBy.COLUMN_VALUE,
            sort=TraceItemAttributeValuesRequest.OrderBy.SORT_SEMVER,
        ),
    )

    assert (
        request.order_by.sort
        == TraceItemAttributeValuesRequest.OrderBy.SORT_SEMVER
    )
    # the field round-trips through serialization
    roundtripped = TraceItemAttributeValuesRequest()
    roundtripped.ParseFromString(request.SerializeToString())
    assert (
        roundtripped.order_by.sort
        == TraceItemAttributeValuesRequest.OrderBy.SORT_SEMVER
    )


def test_example_time_series_cross_item_query() -> None:
    """
    Find the number of spans with http.client over time in traces containing a span with op = 'db' that also contain errors with message = 'timeout'
    """
    TimeSeriesRequest(
        meta=COMMON_META,
        expressions=[
            Expression(
                aggregation=AttributeAggregation(
                    aggregate=Function.FUNCTION_COUNT,
                    key=AttributeKey(type=AttributeKey.TYPE_INT, name="span.duration"),
                ),
            ),
        ],
        filter=TraceItemFilter(
            comparison_filter=ComparisonFilter(
                key=AttributeKey(
                    type=AttributeKey.TYPE_STRING,
                    name="span.op",
                ),
                op=ComparisonFilter.OP_EQUALS,
                value=AttributeValue(val_str="http.client"),
            ),
        ),
        trace_filters=[
            TraceItemFilterWithType(
                item_type=TraceItemType.TRACE_ITEM_TYPE_SPAN,
                filter=TraceItemFilter(
                    comparison_filter=ComparisonFilter(
                        key=AttributeKey(
                            type=AttributeKey.TYPE_STRING,
                            name="span.op",
                        ),
                        op=ComparisonFilter.OP_EQUALS,
                        value=AttributeValue(val_str="db"),
                    ),
                ),
            ),
            TraceItemFilterWithType(
                item_type=TraceItemType.TRACE_ITEM_TYPE_ERROR,
                filter=TraceItemFilter(
                    comparison_filter=ComparisonFilter(
                        key=AttributeKey(
                            type=AttributeKey.TYPE_STRING,
                            name="error.message",
                        ),
                        op=ComparisonFilter.OP_EQUALS,
                        value=AttributeValue(val_str="timeout"),
                    ),
                ),
            ),
        ],
    )

def test_example_attribute_key_expression() -> None:
    '''
    multiplying two columns together in an aggregation.
    example case: average game size in bytes when game_size is stored in different units across trace items (KB, MB, GB)
    '''
    AttributeConditionalAggregation(
        aggregate=Function.FUNCTION_AVG,
        expression=AttributeKeyExpression(
            formula=AttributeKeyExpression.Formula(
                op=AttributeKeyExpression.Op.OP_MULT,
                left=AttributeKeyExpression(key=AttributeKey(type=AttributeKey.TYPE_DOUBLE, name="game_size")),
                right=AttributeKeyExpression(key=AttributeKey(type=AttributeKey.TYPE_INT, name="game_size_unit_mult")),
            ),
        ),
    )


def test_example_attribute_key_expression_literal() -> None:
    '''
    using a numeric constant as an operand inside an aggregation.
    example case: two timestamps recorded in different units, where the constant
    converts milliseconds to seconds so the subtraction is meaningful.
    p99((ingested_at_ms / 1000) - received_at_seconds)
    '''
    AttributeConditionalAggregation(
        aggregate=Function.FUNCTION_P99,
        expression=AttributeKeyExpression(
            formula=AttributeKeyExpression.Formula(
                op=AttributeKeyExpression.Op.OP_SUB,
                left=AttributeKeyExpression(
                    formula=AttributeKeyExpression.Formula(
                        op=AttributeKeyExpression.Op.OP_DIV,
                        left=AttributeKeyExpression(key=AttributeKey(type=AttributeKey.TYPE_DOUBLE, name="ingested_at_ms")),
                        right=AttributeKeyExpression(literal=Literal(val_double=1000.0)),
                    ),
                ),
                right=AttributeKeyExpression(key=AttributeKey(type=AttributeKey.TYPE_DOUBLE, name="received_at_seconds")),
            ),
        ),
    )


def test_trace_item_filter_with_type_join_aggregation_filter() -> None:
    req = TraceItemFilterWithType(
        item_type=TraceItemType.TRACE_ITEM_TYPE_USER_SESSION_STATE,
        join_key=TraceItemFilterWithType.JOIN_KEY_USER,
        aggregation_filter=JoinAggregationFilter(
            comparison_filter=JoinAggregationComparisonFilter(
                aggregation=AttributeAggregation(
                    aggregate=Function.FUNCTION_COUNT,
                    key=AttributeKey(type=AttributeKey.TYPE_STRING, name="session.id"),
                ),
                op=JoinAggregationComparisonFilter.OP_GREATER_THAN,
                val=5,
            ),
        ),
    )

    assert TraceItemFilterWithType.FromString(req.SerializeToString()) == req
