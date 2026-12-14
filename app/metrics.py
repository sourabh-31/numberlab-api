from prometheus_client import Counter, Histogram

REQUEST_COUNT = Counter(
    "numberlab_http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint", "status"],
)

REQUEST_LATENCY = Histogram(
    "numberlab_http_request_duration_seconds",
    "HTTP request latency in seconds",
    ["method", "endpoint"],
)