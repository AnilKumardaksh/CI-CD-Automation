from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title_seen = False
        self.h1_seen = False
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link":
            self.links.append(attrs.get("href", ""))
        if tag == "script":
            self.links.append(attrs.get("src", ""))

    def handle_data(self, data):
        text = data.strip()
        if text and getattr(self, "_inside_title", False):
            self.title_seen = True
        if text and getattr(self, "_inside_h1", False):
            self.h1_seen = True

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "title":
            self._inside_title = True
        elif tag == "h1":
            self._inside_h1 = True
        if tag == "link":
            self.links.append(attrs.get("href", ""))
        elif tag == "script":
            self.links.append(attrs.get("src", ""))

    def handle_endtag(self, tag):
        if tag == "title":
            self._inside_title = False
        elif tag == "h1":
            self._inside_h1 = False


class WebsiteTests(unittest.TestCase):
    def test_required_site_files_exist(self):
        for filename in ("index.html", "style.css", "script.js"):
            with self.subTest(filename=filename):
                self.assertTrue((SITE / filename).is_file())

    def test_html_has_title_and_main_heading(self):
        parser = SiteParser()
        parser.feed((SITE / "index.html").read_text(encoding="utf-8"))
        self.assertTrue(parser.title_seen, "HTML page should contain a title.")
        self.assertTrue(parser.h1_seen, "HTML page should contain a main heading.")

    def test_local_assets_exist(self):
        parser = SiteParser()
        parser.feed((SITE / "index.html").read_text(encoding="utf-8"))
        for asset in ("style.css", "script.js"):
            self.assertIn(asset, parser.links)
            self.assertTrue((SITE / asset).is_file())


if __name__ == "__main__":
    unittest.main()
