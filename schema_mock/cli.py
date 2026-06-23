"""schema-mock CLI — generate fake data from a JSON Schema."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .__version__ import __version__
from .generate import generate


def _read(path: str) -> str:
    return sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8")


def cmd_gen(args: argparse.Namespace) -> int:
    try:
        schema = json.loads(_read(args.schema))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    instances = generate(schema, count=args.count, seed=args.seed, optionals=args.optionals)
    if args.jsonl:
        for inst in instances:
            print(json.dumps(inst, sort_keys=args.sort_keys))
    else:
        payload = instances if (args.count != 1 or args.array) else instances[0]
        indent = None if args.compact else 2
        print(json.dumps(payload, indent=indent, sort_keys=args.sort_keys))
    return 0


def cmd_version(_: argparse.Namespace) -> int:
    print(f"schema-mock {__version__}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="schema-mock",
        description="Generate synthetic data that conforms to a JSON Schema (deterministic, seeded).",
    )
    p.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command")

    pg = sub.add_parser("gen", help="Generate data from a schema")
    pg.add_argument("schema", help="JSON Schema file, or '-' for stdin")
    pg.add_argument("-n", "--count", type=int, default=1, help="How many instances (default 1)")
    pg.add_argument("--seed", type=int, default=0, help="PRNG seed (same seed => same output)")
    pg.add_argument("--optionals", choices=["all", "none", "random"], default="all",
                    help="Whether to emit optional (non-required) properties")
    pg.add_argument("--jsonl", action="store_true", help="One instance per line (JSONL)")
    pg.add_argument("--array", action="store_true", help="Always wrap output in an array, even for count=1")
    pg.add_argument("--compact", action="store_true", help="Single-line JSON")
    pg.add_argument("--sort-keys", action="store_true", help="Sort object keys")
    pg.set_defaults(func=cmd_gen)

    sub.add_parser("version", help="Print version").set_defaults(func=cmd_version)
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not getattr(args, "command", None):
        parser.print_help()
        sys.exit(0)
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
