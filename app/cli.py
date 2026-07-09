import argparse
import json
from pathlib import Path
import yaml

from .generator import generate_config
from .validator import validate_config


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate validated YAML from report metadata.")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    metadata = json.loads(Path(args.input).read_text(encoding="utf-8"))
    config = generate_config(metadata)
    errors = validate_config(config)
    if errors:
        raise SystemExit("Validation failed: " + "; ".join(errors))

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(yaml.safe_dump(config, sort_keys=False), encoding="utf-8")
    print(f"Generated {output} with confidence={config['generation']['confidence']}")


if __name__ == "__main__":
    main()
