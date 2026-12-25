import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile


class Distribution(unittest.TestCase):
    def test_archive(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree("rowguard", root / "rowguard")
            subprocess.run([sys.executable, str(Path("scripts/build.py").resolve())],
                           cwd=root, check=True, capture_output=True, timeout=20)
            archive = root / "dist" / "rowguard.pyz"
            with ZipFile(archive) as built:
                self.assertTrue(all(name.endswith(".py") for name in built.namelist()))
            result = subprocess.run([sys.executable, "-I", str(archive), "check", "-"],
                                    cwd=root, input=b"a\n1\n", capture_output=True, timeout=20)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(b"PASS", result.stdout)
