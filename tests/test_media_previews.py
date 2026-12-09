"""Reviewed, optional preview media must be safe and match the public catalog."""
import json
import unittest
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
MEDIA = ROOT / "docs" / "media.json"


class PreviewMediaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.apps = json.loads((ROOT / "data/apps.json").read_text(encoding="utf-8"))
        cls.media = json.loads(MEDIA.read_text(encoding="utf-8"))

    def test_previews_only_refer_to_approved_catalog_entries(self):
        ids = {app["id"] for app in self.apps}
        self.assertIsInstance(self.media, dict)
        self.assertGreater(len(self.media), 0)
        self.assertTrue(set(self.media).issubset(ids))

    def test_media_manifest_contains_only_reviewed_public_image_urls(self):
        required = {"image_url", "source_url", "alt", "label"}
        for identifier, item in self.media.items():
            with self.subTest(identifier=identifier):
                self.assertEqual(set(item), required)
                for field in required:
                    self.assertIsInstance(item[field], str)
                    self.assertTrue(item[field])
                    self.assertEqual(item[field], item[field].strip())
                    self.assertLessEqual(len(item[field]), 500)
                raw = urlsplit(item["image_url"])
                origin = urlsplit(item["source_url"])
                self.assertEqual((raw.scheme, raw.netloc), ("https", "raw.githubusercontent.com"))
                self.assertEqual((origin.scheme, origin.netloc), ("https", "github.com"))
                self.assertFalse(raw.query or raw.fragment or origin.query or origin.fragment)
                self.assertTrue(raw.path.lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".webp")))
                parts = raw.path.split("/")
                self.assertGreaterEqual(len(parts), 5)
                self.assertEqual(parts[0], "")
                self.assertTrue(all(parts[1:]))
                expected = "/" + parts[1] + "/" + parts[2] + "/blob/" + "/".join(parts[3:])
                self.assertEqual(origin.path, expected)

    def test_ui_uses_safe_lazy_images_and_missing_media_is_optional(self):
        script = (ROOT / "docs/app.mjs").read_text(encoding="utf-8")
        html = (ROOT / "docs/index.html").read_text(encoding="utf-8")
        self.assertIn('fetch("./media.json"', script)
        self.assertIn('img.loading = "lazy"', script)
        self.assertIn('img.decoding = "async"', script)
        self.assertIn('imageURL.hostname !== "raw.githubusercontent.com"', script)
        self.assertIn('sourceURL.hostname !== "github.com"', script)
        self.assertIn('if (preview) card.append(preview);', script)
        self.assertIn('} catch { /* Optional previews must never block the directory. */ }', script)
        self.assertIn('.cards.list .app-preview { display:none; }', html)
        self.assertNotIn("innerHTML", script)


if __name__ == "__main__":
    unittest.main()
