"""UNG node adapters for schema-mock — seeded mock records from a JSON Schema.

Pure top-level function over the documented public API (``generate``).  Same
schema + same seed produces byte-for-byte identical records.  Returns a dict
keyed by the declared output port names.
"""
from __future__ import annotations

from typing import Any

from schema_mock import generate


def generate_records(schema: dict, count: int = 1, seed: int = 0,
                     optionals: str = "all") -> dict[str, Any]:
    """Generate deterministic instances conforming to a JSON Schema (draft 2020-12 subset)."""
    return {"records": generate(dict(schema), count=int(count), seed=int(seed),
                                optionals=optionals)}


NODES = [
    {
        "fn": generate_records,
        "id": "amarel.schemamock.generate-records",
        "capabilities": ["schema.mock", "records.generate"],
        "summary": "Generate seeded, deterministic mock instances that conform to a JSON Schema.",
        "inputs": [
            {"name": "schema", "type_id": "amarel.types.schema",
             "description": "JSON Schema (type/properties/required/items/enum/const/anyOf/format/bounds)."},
        ],
        "outputs": [
            {"name": "records", "type_id": "amarel.types.records",
             "description": "List of generated instances conforming to the schema."},
        ],
        "parameters": [
            {"name": "count", "value_type": "integer", "default": 1,
             "required": False},
            {"name": "seed", "value_type": "integer", "default": 0,
             "required": False},
            {"name": "optionals", "value_type": "string", "default": "all",
             "required": False, "choices": ["all", "none", "random"]},
        ],
        "effects": [],
        "determinism": "deterministic",
        "idempotency": "idempotent",
        "tags": ["license.mit", "runtime.python", "dependency-free"],
    },
]
