from app.infra.tracing.config import request_id, REQUEST_ID_KEY


class RequestIdProcessor:
    """
    Add request ID to all log entries
    """

    def __call__(self, logger, method_name, event_dict):
        # Gracefully handle cases where the ContextVar has not been set
        try:
            corr_id = request_id.get()
        except LookupError:  # pragma: no cover – defensive guard
            corr_id = None
        if corr_id:
            event_dict[REQUEST_ID_KEY] = corr_id
        return event_dict
