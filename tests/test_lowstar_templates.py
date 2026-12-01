import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class LowstarTemplateTests(unittest.TestCase):
    def test_each_indexed_variant_has_a_template(self):
        index = json.loads((ROOT / "index/characters_lowstar.json").read_text(encoding="utf-8"))
        for name, character in index.items():
            for element, variant in character.items():
                if not isinstance(variant, dict):
                    continue
                with self.subTest(character=name, element=element):
                    directory = ROOT / "image" / variant["path"]
                    self.assertTrue(any(p.is_file() for p in directory.rglob("*.png")), directory)
