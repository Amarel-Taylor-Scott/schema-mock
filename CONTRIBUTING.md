# Contributing

Thanks for helping improve **schema-mock**!

## Dev setup

```bash
pip install -e ".[dev]"
pytest -q                    # fully offline
```

## Where things live

- **Generator (keyword handling, seeded PRNG)** -> `schema_mock/generate.py`
- **CLI (`gen` / `version`)** -> `schema_mock/cli.py`

Keep it **dependency-free** (json + random + argparse). New keyword support comes with
tests that assert (a) generated values satisfy the constraint and (b) output stays
**deterministic** for a fixed seed.

## Design rules

- **Determinism is a contract.** Same schema + same seed ⇒ identical output. Never read
  the wall clock or an unseeded RNG.
- Generation must always produce data that *validates* against the input schema for the
  keywords we support — generating invalid data is a bug.
- Unknown keywords are ignored, not errors.

## Reporting issues

Use the issue templates. For anything security-sensitive, see [SECURITY.md](SECURITY.md).
