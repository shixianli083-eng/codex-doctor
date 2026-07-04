from dataclasses import dataclass
from typing import Optional


@dataclass
class CheckResult:
    name: str
    status: str
    message: str
    suggestion: str
    detail: Optional[str] = None
    data: Optional[dict] = None
    elapsed_ms: Optional[float] = None


def pass_result(name, message, suggestion="", detail=None, data=None):
    return CheckResult(name, "pass", message, suggestion, detail, data)


def warn_result(name, message, suggestion, detail=None, data=None):
    return CheckResult(name, "warn", message, suggestion, detail, data)


def fail_result(name, message, suggestion, detail=None, data=None):
    return CheckResult(name, "fail", message, suggestion, detail, data)
