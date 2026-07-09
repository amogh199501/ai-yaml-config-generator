from app.generator import generate_config
from app.validator import validate_config


def test_generate_valid_config():
    metadata = {
        "report_name": "Sample Report",
        "source": {"type": "sqlite", "table": "Sample"},
        "columns": [{"source": "Amount", "target": "amount", "required": True}],
    }
    config = generate_config(metadata)
    assert validate_config(config) == []
    assert config["generation"]["confidence"] == 1.0
    assert config["generation"]["requires_human_review"] is False
