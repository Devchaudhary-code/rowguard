import argparse
import json
import sys

from . import __version__
from .engine import scan
from .errors import InputError
from .files import emit, load_contract, source
from .profile import infer
from .render import as_json, summary
from .report import report
from .source import DELIMITERS

FORMATS = {"text": summary, "json": as_json, "html": report}


def parser():
    root = argparse.ArgumentParser(prog="rowguard", description="Offline CSV quality gate")
    root.add_argument("--version", action="version", version=__version__)
    commands = root.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check", help="inspect a table and return 1 for findings")
    check.add_argument("-c", "--contract", help="version 1 JSON rules")
    check.add_argument("-f", "--format", choices=FORMATS, default="text")
    check.add_argument("--limit", type=int, default=50, help="sample size (0–1000)")
    draft = commands.add_parser("infer", help="draft a contract containing column names")
    for command in (check, draft):
        command.add_argument("input", help="CSV file or - for stdin")
        command.add_argument("-d", "--delimiter", choices=DELIMITERS, default="comma")
        command.add_argument("-o", "--output", help="new file, defaults to stdout")
    return root


def execute(args):
    with source(args.input) as stream:
        if args.command == "infer":
            spec = infer(stream, args.delimiter)
            payload = json.dumps(spec, indent=2) + "\n"
            if len(payload) > 262144:
                raise InputError("Inferred contract exceeds 256 KiB.")
            status = 0
        else:
            if not 0 <= args.limit <= 1000:
                raise InputError("Sample limit must be between 0 and 1000.")
            spec = load_contract(args.contract) if args.contract is not None else None
            result = scan(stream, spec, args.delimiter, args.limit)
            payload = FORMATS[args.format](result)
            status = int(bool(result.counts))
    emit(payload, args.output)
    return status


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        return execute(args)
    except InputError as error:
        print(f"rowguard: {error}", file=sys.stderr)
    except FileExistsError:
        print("rowguard: output already exists.", file=sys.stderr)
    except (OSError, ValueError):
        print("rowguard: cannot read input or write output.", file=sys.stderr)
    return 2
