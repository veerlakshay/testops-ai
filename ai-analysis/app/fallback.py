import re


def heuristic_analyze(log: str) -> dict:
    log_lower = log.lower()
    if "timeout" in log_lower or re.search(r"\bwait\b.*exceed", log_lower):
        return _resp("Timeout waiting for element or API", "normal", "Increase timeout or add waits", 0.8)
    if "404" in log_lower or "not found" in log_lower:
        return _resp("Resource not found (404)", "normal", "Verify endpoint/selector and data setup", 0.75)
    if "assert" in log_lower or "assertionerror" in log_lower:
        return _resp("Assertion failed", "normal", "Update expectation or fix regression", 0.7)
    if "selector" in log_lower and "not" in log_lower and "found" in log_lower:
        return _resp("UI selector not found", "normal", "Stabilize selector or wait for render", 0.8)
    if "connection" in log_lower and "refused" in log_lower:
        return _resp("Service unavailable / connection refused", "critical", "Check service health and network", 0.85)
    return _resp("Unknown error", "normal", "Inspect logs and rerun with debug", 0.5)


def _resp(cause: str, severity: str, fix: str, conf: float) -> dict:
    return {
        "probable_cause": cause,
        "severity": severity,
        "suggested_fix": fix,
        "confidence": conf,
        "model": "heuristic",
    }

