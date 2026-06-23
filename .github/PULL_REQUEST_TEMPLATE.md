## What does this PR do?

<!-- New keyword support? CLI flag? generator fix? -->

## Checklist

- [ ] Tests added/updated and `pytest -q` passes (offline)
- [ ] `python -m compileall schema_mock` is clean
- [ ] Generated data validates against the schema; output stays deterministic for a fixed seed
- [ ] Stays dependency-free (json + random + argparse)
