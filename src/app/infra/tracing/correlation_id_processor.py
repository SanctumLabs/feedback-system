from app.infra.tracing.config import correlation_id, CORRELATION_ID_KEY


class CorrelationIdProcessor:
    """
    Add correlation ID to all log entries
    """

    def __call__(self, logger, method_name, event_dict):
        # Fail-safe: return None instead of raising LookupError when not set
        corr_id = correlation_id.get(None)
        if corr_id:
            event_dict[CORRELATION_ID_KEY] = corr_id
        return event_dict
