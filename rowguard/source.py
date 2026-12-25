import csv

from .errors import InputError

DELIMITERS = {"comma": ",", "semicolon": ";", "tab": "\t", "pipe": "|"}


def records(stream, delimiter="comma"):
    try:
        reader = csv.reader(stream, delimiter=DELIMITERS[delimiter], strict=True)
        for row in reader:
            if len(row) > 256:
                raise InputError("Too many fields in a record.")
            yield row
    except (csv.Error, UnicodeError):
        raise InputError("Invalid UTF-8, quoting or field size.") from None
