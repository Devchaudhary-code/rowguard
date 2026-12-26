import argparse
import json
import sys

from . import __version__
from .engine import scan
from .errors import InputError
from .files import emit, load_contract, source
from .overview import overview
from . import overview_render
from .profile import infer
from .render import as_json, summary
from .report import report
from .source import DELIMITERS

FORMATS = {"text": summary, "json": as_json, "html": report}


class Parser(argparse.ArgumentParser):
    def __init__(self, **kwargs):
        super().__init__(allow_abbrev=False, **kwargs)

    def error(self, message):
        # Standard argparse messages may quote filenames or other user data.
        self.print_usage(sys.stderr)
        self.exit(2, f"{self.prog}: invalid arguments. Run {self.prog} --help.\n")


class Once(argparse.Action):
    def __call__(self, parser, namespace, values, option_string=None):
        seen = vars(namespace).setdefault("_seen", set())
        if self.dest in seen:
            parser.exit(2, f"{parser.prog}: specify {self.option_strings[-1]} only once.\n")
        seen.add(self.dest)
        setattr(namespace, self.dest, values)


def parser():
    root = Parser(prog="rowguard", description="Offline CSV quality gate")
    root.add_argument("--version", action="version", version=__version__)
    commands = root.add_subparsers(dest="command", required=True)
    lint = commands.add_parser("lint", help="validate a JSON contract without input data")
    lint.add_argument("contract", help="version 1 JSON rules")
    check = commands.add_parser("check", help="inspect a table and return 1 for findings")
    check.add_argument("-c", "--contract", action=Once, help="version 1 JSON rules")
    check.add_argument("-f", "--format", action=Once, choices=FORMATS, default="text")
    check.add_argument("--limit", type=int, action=Once, default=50, help="sample size (0-1000)")
    draft = commands.add_parser(
        "infer", help="draft a contract containing column names",
        description="Requires a header and data. The first record is copied into the contract.")
    profile = commands.add_parser(
        "profile", help="summarize columns without printing source values",
        description="Inspect a rectangular file with a header. Use check for validation.")
    profile.add_argument("-f", "--format", action=Once, choices=FORMATS, default="text")
    for command in (check, draft, profile):
        command.add_argument("input", help="CSV file or - for stdin")
        command.add_argument("-d", "--delimiter", action=Once, choices=DELIMITERS,
                             default="comma", help="default comma, no automatic detection")
        command.add_argument("-o", "--output", action=Once, help="new file, defaults to stdout")
    return root


def execute(args):
    if args.command == "lint":
        spec = load_contract(args.contract)
        emit(f"VALID | {len(spec['columns'])} columns\n", None)
        return 0
    if args.command == "check":
        if not 0 <= args.limit <= 1000:
            raise InputError("Sample limit must be between 0 and 1000.")
        spec = load_contract(args.contract) if args.contract is not None else None
    with source(args.input) as stream:
        if args.command == "profile":
            renderers = {"text": overview_render.summary, "json": overview_render.as_json,
                         "html": overview_render.report}
            payload = renderers[args.format](overview(stream, args.delimiter))
            status = 0
        elif args.command == "infer":
            spec = infer(stream, args.delimiter)
            payload = json.dumps(spec, indent=2) + "\n"
            if len(payload) > 262144:
                raise InputError("Inferred contract exceeds 256 KiB.")
            status = 0
        else:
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
