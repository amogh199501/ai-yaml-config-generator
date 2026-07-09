from __future__ import annotations

from typing import Any


def validate_config(config: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    report = config.get("report")
    if not isinstance(report, dict):
        return ["Missing report object"]

    if not report.get("name"):
        errors.append("Missing report.name")

    source = report.get("source")
    if not isinstance(source, dict) or not source.get("type") or not source.get("table"):
        errors.append("report.source must contain type and table")

    mappings = report.get("mappings")
    if not isinstance(mappings, list) or not mappings:
        errors.append("report.mappings must contain at least one mapping")
    else:
        for index, mapping in enumerate(mappings, start=1):
            if not mapping.get("source") or not mapping.get("target"):
                errors.append(f"mapping {index} requires source and target")
    return errors
