"""Run from the root of a clean Git checkout."""
import subprocess
import sys
import tomllib
from pathlib import Path, PurePosixPath

from rowguard import __version__


def private_artifact(name):
    """Git returns slash-separated paths on all supported platforms."""
    path = PurePosixPath(name.casefold())
    return (
        "private" in path.parts[:-1]
        or path.name.startswith(".env")
        or path.name.endswith(".report.json")
        or (path.name.startswith("private-") and path.name.endswith(".json"))
        or path.suffix in {".pem", ".key", ".sqlite", ".html", ".tsv", ".xlsx", ".log"}
        or (path.suffix == ".csv" and path.parent != PurePosixPath("examples"))
    )


def main():
    tracked = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
    for name in filter(None, tracked):
        if private_artifact(name):
            raise SystemExit("Review tracked private artifacts before release.")
    project = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))["project"]
    if project["version"] != __version__ or project["dependencies"]:
        raise SystemExit("Review package version and runtime dependencies.")
    for command in [
        ["compileall", "-q", "rowguard", "tests", "scripts"],
        ["unittest", "discover"],
        ["rowguard", "check", "examples/settlement.csv", "-d", "semicolon",
         "-c", "examples/settlement.json"]
    ]:
        subprocess.run([sys.executable, "-m", *command], check=True)


if __name__ == "__main__":
    main()
