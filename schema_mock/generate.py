"""Generate synthetic data that conforms to a JSON Schema (subset of draft 2020-12).

Deterministic: given the same schema and seed, the output is byte-for-byte stable.
This is the inverse of inferring a schema from data — feed it a schema and get
realistic-looking sample instances for tests, fixtures, demos, and load data.

Supported keywords: ``type`` (string or list), ``properties``, ``required``,
``items``, ``enum``, ``const``, ``format`` (date-time/date/email/uri), ``anyOf``,
``minimum``/``maximum``, ``minItems``/``maxItems``, ``minLength``/``maxLength``.
Unknown keywords are ignored.
"""

from __future__ import annotations

import random
from typing import Any

_WORDS = [
    "alpha", "bravo", "comet", "delta", "ember", "flint", "grove", "harbor",
    "indigo", "juniper", "kelp", "lumen", "maple", "nimbus", "onyx", "petal",
    "quartz", "ripple", "summit", "tundra", "umbra", "violet", "willow", "zephyr",
]
_DOMAINS = ["example.com", "test.org", "sample.net", "demo.io"]


class Generator:
    """Stateful, seeded generator. One instance == one reproducible stream."""

    def __init__(self, *, seed: int = 0, optionals: str = "all", max_depth: int = 12):
        self.rng = random.Random(seed)
        self.optionals = optionals          # "all" | "none" | "random"
        self.max_depth = max_depth

    # -- scalars ----------------------------------------------------------
    def _string(self, schema: dict) -> str:
        fmt = schema.get("format")
        if fmt == "email":
            return f"{self.rng.choice(_WORDS)}@{self.rng.choice(_DOMAINS)}"
        if fmt == "uri":
            return f"https://{self.rng.choice(_DOMAINS)}/{self.rng.choice(_WORDS)}"
        if fmt == "date":
            return self._date()[:10]
        if fmt == "date-time":
            return self._date()
        word = self.rng.choice(_WORDS)
        lo = schema.get("minLength", 0)
        hi = schema.get("maxLength", max(lo, len(word)))
        if len(word) < lo:
            word = (word * (lo // len(word) + 1))[:lo]
        if len(word) > hi:
            word = word[:hi]
        return word

    def _date(self) -> str:
        y = self.rng.randint(2000, 2030)
        mo = self.rng.randint(1, 12)
        d = self.rng.randint(1, 28)
        h = self.rng.randint(0, 23)
        mi = self.rng.randint(0, 59)
        s = self.rng.randint(0, 59)
        return f"{y:04d}-{mo:02d}-{d:02d}T{h:02d}:{mi:02d}:{s:02d}Z"

    def _integer(self, schema: dict) -> int:
        lo = schema.get("minimum", 0)
        hi = schema.get("maximum", lo + 1000)
        lo, hi = int(lo), int(hi)
        if hi < lo:
            hi = lo
        return self.rng.randint(lo, hi)

    def _number(self, schema: dict) -> float:
        lo = float(schema.get("minimum", 0.0))
        hi = float(schema.get("maximum", lo + 1000.0))
        if hi < lo:
            hi = lo
        return round(self.rng.uniform(lo, hi), 4)

    # -- composites -------------------------------------------------------
    def _choose_type(self, schema: dict) -> str:
        t = schema.get("type")
        if isinstance(t, list):
            # deterministic but seed-influenced: avoid always-null
            non_null = [x for x in t if x != "null"]
            return self.rng.choice(non_null) if non_null else "null"
        if isinstance(t, str):
            return t
        # no type given: infer from structure
        if "properties" in schema:
            return "object"
        if "items" in schema:
            return "array"
        if "enum" in schema or "const" in schema:
            return "enum"
        return "string"

    def _include_optional(self) -> bool:
        if self.optionals == "all":
            return True
        if self.optionals == "none":
            return False
        return self.rng.random() < 0.5

    def generate(self, schema: dict, depth: int = 0) -> Any:
        if "const" in schema:
            return schema["const"]
        if "enum" in schema:
            return self.rng.choice(schema["enum"])
        if "anyOf" in schema and schema["anyOf"]:
            return self.generate(self.rng.choice(schema["anyOf"]), depth)

        if depth >= self.max_depth:
            return None

        t = self._choose_type(schema)
        if t == "null":
            return None
        if t == "boolean":
            return self.rng.choice([True, False])
        if t == "integer":
            return self._integer(schema)
        if t == "number":
            return self._number(schema)
        if t == "string":
            return self._string(schema)
        if t == "array":
            items = schema.get("items", {"type": "string"})
            lo = schema.get("minItems", 1)
            hi = schema.get("maxItems", max(lo, 3))
            n = self.rng.randint(lo, hi) if hi >= lo else lo
            return [self.generate(items, depth + 1) for _ in range(n)]
        if t == "object":
            props = schema.get("properties", {})
            required = set(schema.get("required", []))
            out: dict = {}
            for key, sub in props.items():
                if key in required or self._include_optional():
                    out[key] = self.generate(sub, depth + 1)
            return out
        # fallback
        return self._string(schema)


def generate(schema: dict, *, count: int = 1, seed: int = 0,
             optionals: str = "all") -> list:
    """Generate ``count`` instances conforming to ``schema`` (deterministic per seed)."""
    gen = Generator(seed=seed, optionals=optionals)
    return [gen.generate(schema) for _ in range(count)]
