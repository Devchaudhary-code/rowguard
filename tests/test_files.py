import os
import tempfile
import unittest
from pathlib import Path

from rowguard.files import emit, source


class Files(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "output"
            emit("\ufeffMünchen\r\n", path)
            with self.assertRaises(FileExistsError):
                emit("replace", path)
            with source(path) as stream:
                self.assertEqual(stream.read(), "München\r\n")
            if os.name == "posix":
                self.assertEqual(path.stat().st_mode & 0o077, 0)
