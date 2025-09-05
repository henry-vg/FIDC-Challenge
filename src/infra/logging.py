from __future__ import annotations

import json
import logging
import sys
from typing import Any, Dict, Iterable, Mapping
from src.infra.config import Config


def setup_logging(config: Config) -> None:
    if getattr(setup_logging, "_configured", False):
        return

    root = logging.getLogger()
    for h in list(root.handlers):
        root.removeHandler(h)

    root.setLevel(_to_level(config.LOG_LEVEL))

    formatter = JsonFormatter() if config.LOG_JSON_FORMAT else TextFormatter()

    if config.LOG_STREAM:
        sh = logging.StreamHandler(stream=sys.stdout)
        sh.setFormatter(formatter)
        root.addHandler(sh)

    if config.LOG_FILENAME:
        fh = logging.FileHandler(config.LOG_FILENAME)
        fh.setFormatter(formatter)
        root.addHandler(fh)

    _StackInfo.include_stack = config.LOG_INCLUDE_STACK

    setattr(setup_logging, "_configured", True)


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)


def bind(logger: logging.Logger, **context: Any) -> logging.LoggerAdapter:
    base = context.copy()

    class _Adapter(logging.LoggerAdapter):
        def process(self, msg: Any, kwargs: Dict[str, Any]):
            extra = kwargs.get("extra", {})
            merged = {**base, **extra} if isinstance(extra, Mapping) else base
            kwargs["extra"] = merged
            return msg, kwargs

    return _Adapter(logger, {})


class _StackInfo:
    include_stack: bool = False


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload = {
            "time": self.formatTime(record, datefmt="%Y-%m-%dT%H:%M:%S%z"),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "line": record.lineno,
        }

        for k, v in _safe_dict(record.__dict__).items():
            if k in _RESERVED_KEYS:
                continue
            payload[k] = v

        if _StackInfo.include_stack and record.exc_info:
            payload["exc_type"] = getattr(
                record.exc_info[0], "__name__", str(record.exc_info[0]))
            payload["exc_msg"] = str(record.exc_info[1])
            payload["stack"] = self.formatException(record.exc_info)

        return json.dumps(payload, ensure_ascii=False, default=_stringify)


class TextFormatter(logging.Formatter):
    _base = logging.Formatter(
        fmt="[{asctime}] {levelname} {name}: {message}",
        datefmt="%Y-%m-%d %H:%M:%S",
        style="{",
    )

    def format(self, record: logging.LogRecord) -> str:
        base = self._base.format(record)
        extras = []
        for k, v in _safe_dict(record.__dict__).items():
            if k in _RESERVED_KEYS:
                continue
            extras.append(f"{k}={_stringify(v)}")
        if extras:
            base += " | " + " ".join(extras)
        if _StackInfo.include_stack and record.exc_info:
            base += "\n" + self.formatException(record.exc_info)
        return base


_RESERVED_KEYS: Iterable[str] = {
    "name", "msg", "args", "levelname", "levelno", "pathname", "filename",
    "module", "exc_info", "exc_text", "stack_info", "lineno", "funcName",
    "created", "msecs", "relativeCreated", "thread", "threadName", "process",
    "processName", "asctime", "message"
}


def _safe_dict(d: Mapping[str, Any]) -> Dict[str, Any]:
    try:
        return dict(d)
    except Exception:
        return {}


def _stringify(obj: Any) -> str:
    try:
        return str(obj)
    except Exception:
        return "<unserializable>"


def _to_level(level: str) -> int:
    mapping = {
        "CRITICAL": logging.CRITICAL,
        "ERROR": logging.ERROR,
        "WARNING": logging.WARNING,
        "INFO": logging.INFO,
        "DEBUG": logging.DEBUG,
        "NOTSET": logging.NOTSET,
    }
    return mapping.get(level.upper(), logging.INFO)
