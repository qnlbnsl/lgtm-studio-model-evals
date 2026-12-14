#!/usr/bin/env python3
"""Check that the model list is valid JSON and every report matches its schema."""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

root = Path(__file__).resolve().parent.parent
failures = 0

model_list = json.loads((root / "model-list.json").read_text(encoding="utf-8"))
for field in ("schema_version", "list_version", "evaluated_through"):
    if field not in model_list:
        print(f"model-list.json: {field} is missing")
        failures += 1

check = Draft202012Validator(json.loads((root / "schemas" / "report.schema.json").read_text(encoding="utf-8")))
for path in sorted((root / "reports").glob("*.json")):
    for error in check.iter_errors(json.loads(path.read_text(encoding="utf-8"))):
        where = "/".join(str(part) for part in error.absolute_path) or "(top)"
        print(f"{path.relative_to(root)}: {where}: {error.message}")
        failures += 1

if failures:
    sys.exit(1)
print("ok")
