# schema-mock

Generate synthetic data that **conforms to a JSON Schema** — deterministic, seeded, and
dependency-free. It's the inverse of inferring a schema from data: hand it a schema, get
realistic sample instances for tests, fixtures, demos, and seed/load data.

```bash
$ schema-mock gen examples/user.schema.json -n 2 --seed 11 --jsonl
{"id": 7412, "name": "ripple", "email": "onyx@demo.io", "role": "guest", "active": true, "created": "2005-09-16T20:39:50Z", "tags": ["delta", "onyx"], "nickname": "juniper"}
{"id": 2324, "name": "comet", "email": "ripple@example.com", "role": "guest", "active": false, "created": "2030-08-21T23:39:41Z", "tags": ["tundra", "alpha"], "nickname": "quartz"}
```

Same schema + same `--seed` ⇒ **byte-for-byte identical output**, so it's safe to commit
generated fixtures and diff them in review.

## Why

- **Test fixtures without hand-writing JSON.** Point it at the schema your code already
  validates against and get conforming objects.
- **Pairs with [`schema-infer`](https://github.com/Amarel-Taylor-Scott/schema-infer).**
  `schema-infer` turns data into a schema; `schema-mock` turns a schema back into data.
  Round-trip them to stress-test a pipeline.
- **Seed/demo data.** Fill a dev database, a Storybook, or an API mock.
- **Load testing.** `-n 100000 --jsonl` streams a lot of plausible records fast.

## Install

```bash
pip install -e .
```

(Or copy the `schema_mock/` package — no dependencies.)

## CLI

```bash
schema-mock gen schema.json                    # one instance (pretty JSON)
schema-mock gen schema.json -n 50 --jsonl      # 50 instances, one per line
schema-mock gen schema.json --seed 7           # reproducible
schema-mock gen schema.json --optionals none   # only required properties
schema-mock gen schema.json --optionals random # ~50% of optional props, by seed
cat schema.json | schema-mock gen -            # stdin
```

| Flag | Meaning |
|------|---------|
| `-n, --count N` | number of instances |
| `--seed S` | PRNG seed; same seed ⇒ same data |
| `--optionals all\|none\|random` | whether non-`required` properties are emitted |
| `--jsonl` | one instance per line |
| `--array` | always wrap in an array, even for `count=1` |
| `--compact` / `--sort-keys` | output formatting |

## Supported schema keywords

`type` (string or list — `null` unions avoid the always-null degenerate case),
`properties`, `required`, `items`, `enum`, `const`, `anyOf`, `format`
(`date-time`/`date`/`email`/`uri`), `minimum`/`maximum`, `minItems`/`maxItems`,
`minLength`/`maxLength`. Unknown keywords are ignored rather than erroring.

## Library

```python
from schema_mock import generate

schema = {
    "type": "object",
    "properties": {"id": {"type": "integer", "minimum": 1}, "name": {"type": "string"}},
    "required": ["id", "name"],
}
rows = generate(schema, count=3, seed=0)   # list of 3 conforming dicts
```

## Notes & limits

- This is a **subset** generator: it covers the keywords above, which is enough for the
  schemas [`schema-infer`](https://github.com/Amarel-Taylor-Scott/schema-infer) emits and
  most hand-written ones. It does not resolve `$ref`, `allOf`, `patternProperties`, or
  regex `pattern` constraints.
- Strings come from a small fixed word pool (plus the `format` generators), so values look
  tidy rather than Lorem-ipsum random — by design, for readable fixtures.
- Generation is structural, not statistical: it produces *valid* data, not data that
  matches a real-world distribution.

## License

[MIT](LICENSE) © 2026 Amarel Taylor Scott
