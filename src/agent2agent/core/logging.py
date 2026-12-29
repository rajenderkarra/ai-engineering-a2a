import json
import logging
import sys
import uuid
from contextvars import ContextVar
from datetime import UTC, datetime
from typing import Any

from agent2agent.config.constants import SENSITIVE_LOG_KEYS
from agent2agent.config.settings import settings

correlation_id: ContextVar[str] = ContextVar("correlation_id", default="")


def new_correlation_id() -> str:
    value = uuid.uuid4().hex
    correlation_id.set(value)
    return value


def set_correlation_id(value: str | None = None) -> str:
    value = value or uuid.uuid4().hex
    correlation_id.set(value)
    return value


def _redact(value: Any, key: str = "") -> Any:
    if key.lower() in SENSITIVE_LOG_KEYS:
        return "[REDACTED]"
    if isinstance(value, dict):
        return {str(k): _redact(v, str(k)) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_redact(item) for item in value]
    if isinstance(value, str) and len(value) > settings.log_payload_limit:
        return value[: settings.log_payload_limit] + "...[TRUNCATED]"
    return value


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload = {
            "timestamp": datetime.now(UTC).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "correlation_id": getattr(record, "correlation_id", correlation_id.get()),
            "message": record.getMessage(),
        }
        extra = getattr(record, "event", None)
        if extra:
            payload.update(_redact(extra))
        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)
        return json.dumps(payload, default=str)


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, settings.log_level))
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(JsonFormatter())
        logger.addHandler(handler)
        logger.propagate = False
    return logger


def log_event(
    logger: logging.Logger,
    message: str,
    *,
    level: int = logging.INFO,
    correlation: str | None = None,
    **event: Any,
) -> None:
    logger.log(
        level,
        message,
        extra={
            "correlation_id": correlation or correlation_id.get(),
            "event": _redact(event),
        },
    )
