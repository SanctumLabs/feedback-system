from app.infra.tracing.config import trace_id, TRACE_ID_KEY


class TraceIdProcessor:
    """
    Add trace ID to all log entries
    """

    def __call__(self, logger, method_name, event_dict):
        corr_id = trace_id.get(None)
        if corr_id:
            event_dict[TRACE_ID_KEY] = corr_id
        return event_dict
