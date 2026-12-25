import io
import os
import sys
import stat
from contextlib import contextmanager, suppress

from .config import decode
from .errors import InputError


@contextmanager
def regular(path):
    if not stat.S_ISREG(os.stat(path).st_mode):
        raise InputError("Expected a regular file.")
    with open(path, "rb") as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise InputError("Expected a regular file.")
        yield stream


def load_contract(path):
    with regular(path) as stream:
        return decode(stream.read(262145))


@contextmanager
def source(path):
    if path == "-":
        text = io.TextIOWrapper(sys.stdin.buffer, encoding="utf-8-sig", newline="")
        try:
            yield text
        finally:
            text.detach()
    else:
        with regular(path) as stream:
            with io.TextIOWrapper(stream, encoding="utf-8-sig", newline="") as text:
                yield text


def emit(payload, path):
    raw = payload.encode("utf-8")
    if path is None:
        output = sys.stdout.buffer
        try:
            output.write(raw)
            output.flush()
        except OSError:
            # Do not retry a failed buffered write at interpreter shutdown.
            with suppress(OSError):
                output.close()
            raise
        return
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0)
    fd = os.open(path, flags, 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(raw)
