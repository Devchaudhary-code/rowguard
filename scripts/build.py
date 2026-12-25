"""Build with python -m scripts.build from the repository root."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


def build():
    target = Path("dist/rowguard.pyz")
    target.parent.mkdir(exist_ok=True)
    with ZipFile(target, "x") as archive:
        for path in sorted(Path("rowguard").glob("*.py")):
            archive.writestr(ZipInfo(path.as_posix()), path.read_bytes(), ZIP_DEFLATED)
        archive.writestr(ZipInfo("__main__.py"),
                         "from rowguard.cli import main\nraise SystemExit(main())\n")
    print(target)


if __name__ == "__main__":
    build()
