"""Run from the root of a clean Git checkout."""
import subprocess
import sys
import tomllib
from pathlib import Path

from rowguard import __version__


def main():
    tracked = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
    for name in filter(None, tracked):
        path = Path(name)
        if path.name.startswith(".env") or path.suffix.lower() in {
            ".pem", ".key", ".sqlite", ".html", ".tsv", ".xlsx", ".log"
        } or (path.suffix.lower() == ".csv" and path.parent != Path("examples")):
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
