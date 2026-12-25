import csv

from .errors import InputError

DELIMITERS = {"comma": ",", "semicolon": ";", "tab": "\t", "pipe": "|"}


def lines(stream, usage):
    remaining = 128 * 1024 * 1024
    while line := stream.readline(262145):
        remaining -= len(line)
        if remaining < 0 or len(line) > 262144:
            raise InputError("Input or physical line exceeds limit.")
        usage[0] += len(line)
        if usage[0] > 1048576:
            raise InputError("Record exceeds 1 Mi characters.")
        yield line


def records(stream, delimiter="comma"):
    try:
        usage = [0]  # Reset only when the parser returns a complete record.
        reader = csv.reader(lines(stream, usage), delimiter=DELIMITERS[delimiter], strict=True)
        for index, row in enumerate(reader):
            usage[0] = 0
            if index > 1000000:
                raise InputError("Too many data records.")
            if reader.line_num > 2000000:
                raise InputError("Too many physical lines.")
            if len(row) > 256:
                raise InputError("Too many fields in a record.")
            yield row
    except (csv.Error, UnicodeError):
        raise InputError("Invalid UTF-8, quoting or field size.") from None
