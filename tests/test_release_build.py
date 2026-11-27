"""Checks for the deployable static-site artifact, not cloud or business E2E."""

from html.parser import HTMLParser
from pathlib import Path
import tempfile
import unittest

from scripts.build import PUBLIC_FILES, ROOT, build


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.local_references = []
        self.anchor_targets = []
        self.meta = {}
        self.canonical = None
        self.headings = 0

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"])
        if tag == "h1":
            self.headings += 1
        if tag == "meta":
            self.meta[values.get("name") or values.get("property")] = values.get("content")
        if tag == "link" and values.get("rel") == "canonical":
            self.canonical = values.get("href")
        for key in ("href", "src"):
            ref = values.get(key, "")
            if ref.startswith("#"):
                self.anchor_targets.append(ref[1:])
            elif ref.startswith("/") and not ref.startswith("//"):
                self.local_references.append(ref)


class ReleaseBuildTests(unittest.TestCase):
    def test_build_contains_only_declared_assets_with_original_bytes(self):
        with tempfile.TemporaryDirectory(prefix="psmn-build-") as directory:
            destination = Path(directory)
            build(destination)
            self.assertEqual({p.name for p in destination.iterdir()}, set(PUBLIC_FILES))
            self.assertIn("hau-truong-ai.png", PUBLIC_FILES)
            self.assertNotIn("preview-giao-dien", {p.name for p in destination.iterdir()})
            for name in PUBLIC_FILES:
                self.assertEqual((destination / name).read_bytes(), (ROOT / name).read_bytes(), name)

    def test_homepage_links_assets_and_metadata_match_artifact(self):
        with tempfile.TemporaryDirectory(prefix="psmn-build-") as directory:
            destination = Path(directory)
            build(destination)
            page = Page()
            page.feed((destination / "index.html").read_text(encoding="utf-8"))
            self.assertEqual(page.headings, 1)
            self.assertEqual(page.canonical, "https://www.phiasaumannhung.com/")
            self.assertNotIn("noindex", (page.meta.get("robots") or "").lower())
            self.assertEqual(set(page.anchor_targets) - page.ids, set())
            for reference in page.local_references:
                if reference != "/":
                    self.assertTrue((destination / reference.lstrip("/")).is_file(), reference)
            self.assertEqual(page.meta.get("og:image"), "https://www.phiasaumannhung.com/og-cover.jpg")

    def test_404_has_home_link_and_is_not_indexed(self):
        page = Page()
        page.feed((ROOT / "404.html").read_text(encoding="utf-8"))
        self.assertEqual(page.headings, 1)
        self.assertIn("noindex", page.meta.get("robots", ""))
        self.assertIn("/", page.local_references)

    def test_build_refuses_unexpected_output_without_removing_it(self):
        with tempfile.TemporaryDirectory(prefix="psmn-build-") as directory:
            destination = Path(directory)
            sentinel = destination / "keep-me.txt"
            sentinel.write_text("preserve", encoding="utf-8")
            with self.assertRaises(SystemExit):
                build(destination)
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "preserve")


if __name__ == "__main__":
    unittest.main()
