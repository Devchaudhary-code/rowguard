"""Lightweight regression check. Review new imports manually too."""
import ast
import unittest
from pathlib import Path


class Boundaries(unittest.TestCase):
    def test_imports(self):
        allowed = set("argparse collections contextlib csv dataclasses datetime decimal "
                      "html io json os re stat sys unicodedata".split())
        for path in Path("rowguard").glob("*.py"):
            tree = ast.parse(path.read_bytes())
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        self.assertIn(alias.name, allowed, path)
                if isinstance(node, ast.ImportFrom) and not node.level:
                    self.assertIn(node.module, allowed, path)
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                    self.assertNotIn(node.func.id, {"eval", "exec", "__import__"}, path)
                if isinstance(node, ast.Attribute):
                    self.assertNotIn(node.attr, {"popen", "system", "startfile"}, path)
