"""CI-only dependency. Runtime uses the standard library."""
import json
from pathlib import Path
from jsonschema import Draft202012Validator

base = Path(__file__).resolve().parents[1]
for path in (base / 'schemas').glob('*.schema.json'):
    schema = json.loads(path.read_text(encoding='utf-8'))
    Draft202012Validator.check_schema(schema)
    if path.name == 'policy.schema.json':
        Draft202012Validator(schema).validate(json.loads(
            (base / 'templates/dotnet.json').read_text(encoding='utf-8')))
