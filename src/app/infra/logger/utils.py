from functools import wraps
import structlog


# Decorator for automatic correlation ID logging
def log_function_call(logger=None):
    """
    Decorator to log function entry/exit with correlation, trace and request IDs

    It can be used with or without arguments:
    @log_function_call()
    async def my_function(): pass

    @log_function_call(logger=my_specific_logger)
    async def another_function(): pass
    """

    def decorator(func):
        @wraps(func)
        async def async_wrapper(*args, **kwargs):
            func_logger = logger or structlog.get_logger(func.__module__)
            func_logger.info(
                "Function called",
                function=func.__name__,
                args_count=len(args),
                kwargs_keys=list(kwargs.keys()),
            )
            try:
                result = await func(*args, **kwargs)
                func_logger.info("Function completed", function=func.__name__)
                return result
            except Exception as e:
                func_logger.error(
                    "Function failed",
                    function=func.__name__,
                    error=str(e),
                    error_type=type(e).__name__,
                )
                raise

        return async_wrapper

    return decorator
