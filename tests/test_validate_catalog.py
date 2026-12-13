import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import validate_catalog as v  # noqa: E402

OK = {"slug": "demo", "nombre": "Demo", "categoria": "x", "url": "https://e.com",
      "colores": {"primary": "#000000", "on-primary": "#FFFFFF", "secondary": "#666666",
                  "accent": "#FF0000", "background": "#FFFFFF", "surface": "#FFFFFF",
                  "text": "#000000", "muted": "#666666", "border": "#EEEEEE"}}


class Tests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(v.validate([OK]), ([], []))

    def test_bad_hex(self):
        bad = {**OK, "colores": {**OK["colores"], "accent": "red"}}
        self.assertTrue(any("accent" in e for e in v.validate([bad])[0]))

    def test_duplicate_slug(self):
        self.assertTrue(any("duplicado" in e for e in v.validate([OK, OK])[0]))

    def test_missing_field(self):
        bad = {k: x for k, x in OK.items() if k != "nombre"}
        self.assertTrue(any("nombre" in e for e in v.validate([bad])[0]))

    def test_low_contrast_warns(self):
        bad = {**OK, "colores": {**OK["colores"], "text": "#EEEEEE"}}
        self.assertTrue(v.validate([bad])[1])

    def test_contrast_ratio(self):
        self.assertAlmostEqual(v.contrast("#000000", "#FFFFFF"), 21.0, places=1)


if __name__ == "__main__":
    unittest.main()
