# Changelog

All notable changes to this project are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-06-23

### Added
- `schema-mock gen` — generate synthetic data conforming to a JSON Schema (subset of
  draft 2020-12): `type` (incl. nullable unions), `properties`/`required`, `items`,
  `enum`, `const`, `anyOf`, `format` (date-time/date/email/uri), and
  `minimum`/`maximum`/`minItems`/`maxItems`/`minLength`/`maxLength`.
- Deterministic, seeded generation (`--seed`); `--count`, `--optionals all|none|random`,
  `--jsonl`, `--array`, `--compact`, `--sort-keys`.
- Library API: `generate`, `Generator`.
- Pure-standard-library implementation (json + random + argparse), offline test suite, and
  CI on Python 3.10–3.12.

[0.1.0]: https://github.com/Amarel-Taylor-Scott/schema-mock/releases/tag/v0.1.0
