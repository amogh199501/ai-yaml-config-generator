# AI-assisted YAML Config Generator

A portfolio sample demonstrating the architecture of an AI-assisted configuration generator with deterministic validation, confidence scoring and human-review gates.

The sample intentionally uses a **local deterministic generator** so it runs without an API key. In a production design, the `generate_config` function can be replaced by an LLM adapter while preserving the same validation and review workflow.

## Problem

Large modernization programs may need configuration files for thousands of legacy reports. Hand-writing each YAML file is slow, inconsistent and difficult to audit.

## Solution flow

```text
Legacy metadata / extracted JSON
          |
          v
   Metadata normalizer
          |
          v
 Configuration generator
          |
          v
  Deterministic validator
          |
          v
 Confidence score + review flag
          |
          +--> Approved YAML
          |
          +--> Human review queue
```

## Design goal

The architecture is designed to support batch generation for **2,000+ report definitions** while keeping schema validation and human review as explicit quality gates.

## Run

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m app.cli --input samples/report_metadata.json --output output/report.yaml
```

## Test

```bash
pytest -q
```

## Portfolio safety

This is a representative implementation only. It contains no private prompts, client schemas, internal report definitions, proprietary code or production credentials.
