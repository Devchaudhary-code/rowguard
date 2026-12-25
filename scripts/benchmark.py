"""Run with python -m scripts.benchmark [record_count]."""
import argparse
import tempfile
import time
import tracemalloc

from rowguard.engine import scan


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rows", type=int, default=100000, nargs="?")
    size = parser.parse_args().rows
    if not 1 <= size <= 1000000:
        parser.error("Choose 1 to 1000000 records.")
    with tempfile.TemporaryFile(mode="w+t", encoding="utf-8", newline="") as stream:
        stream.write("id,price,shipped\n")
        for i in range(size):
            stream.write(f"{i},2.50,2024-01-01\n")
        stream.seek(0)
        spec = {"columns": {"id": {"type": "integer"}, "price": {"type": "decimal"},
                            "shipped": {"type": "date"}}}
        tracemalloc.start()
        start = time.perf_counter()
        result = scan(stream, spec)
        elapsed = time.perf_counter() - start
        peak = tracemalloc.get_traced_memory()[1]
        if result.counts or result.rows != size:
            raise RuntimeError("Unexpected validation result")
        print(f"{size:,} records in {elapsed:.2f}s, {peak:,} peak traced Python bytes")


if __name__ == "__main__":
    main()
