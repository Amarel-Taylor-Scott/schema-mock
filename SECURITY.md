# Security Policy

`schema-mock` reads a JSON Schema locally and emits generated data; it makes no network
calls and never executes input data.

- Generated data is synthetic and seeded — do not treat it as cryptographically random
  (it uses the standard `random` module, seeded for reproducibility).

## Reporting

Use [GitHub's private report form](https://github.com/Amarel-Taylor-Scott/schema-mock/security/advisories/new) for any security concern rather than opening a public
issue.
