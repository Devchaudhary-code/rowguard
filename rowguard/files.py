import os
import stat
from contextlib import contextmanager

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
