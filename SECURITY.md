# Security Policy

`schema-mock` reads a JSON Schema locally and emits generated data; it makes no network
calls and never executes input data.

- Generated data is synthetic and seeded — do not treat it as cryptographically random
  (it uses the standard `random` module, seeded for reproducibility).

## Reporting

Email **amarel.taylor.s@gmail.com** for any security concern rather than opening a public
issue.
