from __future__ import annotations

from typing import Any


def generate_config(metadata: dict[str, Any]) -> dict[str, Any]:
    columns = metadata.get("columns", [])
    mappings = [
        {
            "source": column["source"],
            "target": column["target"],
            "required": bool(column.get("required", False)),
        }
        for column in columns
    ]

    confidence = 1.0 if mappings and all(item["source"] and item["target"] for item in mappings) else 0.5
    return {
        "report": {
            "name": metadata.get("report_name", "unnamed_report"),
            "source": metadata.get("source", {}),
            "mappings": mappings,
        },
        "generation": {
            "confidence": confidence,
            "requires_human_review": confidence < 0.9,
            "mode": "deterministic-local-demo",
        },
    }
