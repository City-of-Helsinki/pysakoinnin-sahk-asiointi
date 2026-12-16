from logger_extra.extras.gunicorn import (
    GunicornAccessLogFilter,
    JsonErrorFormatter,
    JsonFormatter,
)

workers = 3  # Number of worker processes
bind = "0.0.0.0:8000"  # Bind Gunicorn to all interfaces on port 8000
wsgi_app = "pysakoinnin_sahk_asiointi.wsgi:application"  # WSGI application entry point
accesslog = "-"  # Log access to stdout
errorlog = "-"  # Log errors to stderr
limit_request_field_size = 65536  # Limit request header size
capture_output = True  # Capture stdout/stderr in logs
timeout = 60  # Timeout for requests in seconds
graceful_timeout = 60  # Timeout for graceful shutdown
keepalive = 2  # Keep-alive time for connections in seconds
enable_stdio_inheritance = True  # Inherit stdio from the parent process
# Worker Restart Settings
max_requests = 1000  # Restart workers after processing 1000 requests
max_requests_jitter = 50  # Add randomness to avoid mass restarts


logconfig_dict = {
    "version": 1,
    "disable_existing_loggers": False,
    "filters": {
        "context": {
            "()": "logger_extra.filter.LoggerContextFilter",
        },
        "health_checks": {
            "()": GunicornAccessLogFilter,
            "ignored_paths": ["/healthz", "/readiness"],
            "match_trailing_slash": True,
        },
    },
    "formatters": {
        "json_access": {
            "()": JsonFormatter,
        },
        "json_error": {
            "()": JsonErrorFormatter,
        },
        "json_app": {
            "()": "logger_extra.formatter.JSONFormatter",
        },
    },
    "handlers": {
        "access_console": {
            "class": "logging.StreamHandler",
            "formatter": "json_access",
            "stream": "ext://sys.stdout",
        },
        "app_console": {
            "class": "logging.StreamHandler",
            "formatter": "json_app",
            "filters": ["context"],
            "stream": "ext://sys.stdout",
        },
        "error_console": {
            "class": "logging.StreamHandler",
            "formatter": "json_error",
            "filters": ["context"],
            "stream": "ext://sys.stderr",
        },
    },
    "root": {
        "handlers": ["app_console"],
        "level": "INFO",
    },
    "loggers": {
        "gunicorn.access": {
            "level": "INFO",
            "handlers": ["access_console"],
            "filters": ["health_checks"],
            "propagate": False,
        },
        "gunicorn.error": {
            "level": "INFO",
            "handlers": ["error_console"],
            "propagate": False,
        },
    },
}
