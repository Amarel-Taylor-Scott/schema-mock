"""Offline tests for schema-driven data generation."""

from __future__ import annotations

import json
from pathlib import Path

from schema_mock import Generator, generate


def _is_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def test_count_and_determinism():
    schema = {"type": "object", "properties": {"a": {"type": "integer"}}, "required": ["a"]}
    a = generate(schema, count=5, seed=42)
    b = generate(schema, count=5, seed=42)
    assert len(a) == 5
    assert a == b, "same seed must produce identical output"


def test_seed_changes_output():
    schema = {"type": "integer", "minimum": 0, "maximum": 1000000}
    a = generate(schema, count=10, seed=1)
    b = generate(schema, count=10, seed=2)
    assert a != b


def test_required_always_present_optionals_controlled():
    schema = {
        "type": "object",
        "properties": {"req": {"type": "string"}, "opt": {"type": "string"}},
        "required": ["req"],
    }
    none = generate(schema, count=1, seed=0, optionals="none")[0]
    assert "req" in none and "opt" not in none
    all_ = generate(schema, count=1, seed=0, optionals="all")[0]
    assert "req" in all_ and "opt" in all_


def test_types_respected():
    schema = {
        "type": "object",
        "properties": {
            "i": {"type": "integer"},
            "n": {"type": "number"},
            "s": {"type": "string"},
            "b": {"type": "boolean"},
            "arr": {"type": "array", "items": {"type": "integer"}},
        },
        "required": ["i", "n", "s", "b", "arr"],
    }
    out = generate(schema, seed=7)[0]
    assert _is_int(out["i"])
    assert isinstance(out["n"], float)
    assert isinstance(out["s"], str)
    assert isinstance(out["b"], bool)
    assert isinstance(out["arr"], list) and all(_is_int(x) for x in out["arr"])


def test_enum_and_const():
    assert generate({"enum": ["x", "y", "z"]}, count=20, seed=3)[0] in {"x", "y", "z"}
    assert generate({"const": 99}, seed=0)[0] == 99


def test_numeric_bounds():
    for v in generate({"type": "integer", "minimum": 5, "maximum": 9}, count=50, seed=0):
        assert 5 <= v <= 9


def test_array_item_bounds():
    schema = {"type": "array", "items": {"type": "string"}, "minItems": 2, "maxItems": 2}
    for arr in generate(schema, count=20, seed=0):
        assert len(arr) == 2


def test_format_email_and_datetime():
    email = generate({"type": "string", "format": "email"}, seed=0)[0]
    assert "@" in email and "." in email.split("@")[1]
    dt = generate({"type": "string", "format": "date-time"}, seed=0)[0]
    assert dt.endswith("Z") and dt[4] == "-" and dt[10] == "T"
    d = generate({"type": "string", "format": "date"}, seed=0)[0]
    assert len(d) == 10 and d[4] == "-"


def test_nullable_union_can_pick_nonnull():
    # type list excluding the all-null degenerate case
    vals = generate({"type": ["string", "null"]}, count=30, seed=0)
    assert any(v is not None for v in vals)


def test_example_schema_roundtrips_structurally():
    schema = json.loads(
        (Path(__file__).resolve().parent.parent / "examples" / "user.schema.json")
        .read_text(encoding="utf-8")
    )
    out = generate(schema, count=3, seed=11)
    assert len(out) == 3
    for u in out:
        for key in schema["required"]:
            assert key in u, f"missing required {key}"
        assert u["role"] in ["admin", "user", "guest"]
        assert 1 <= u["id"] <= 9999
        assert 1 <= len(u["tags"]) <= 4


def test_generator_class_reproducible_stream():
    g1 = Generator(seed=5)
    g2 = Generator(seed=5)
    s = {"type": "object", "properties": {"x": {"type": "integer"}}, "required": ["x"]}
    assert [g1.generate(s) for _ in range(4)] == [g2.generate(s) for _ in range(4)]
