from html.parser import HTMLParser
from pathlib import Path
import re
import unittest


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.urls = [], []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == "id":
                self.ids.append(value)
            if key in ("src", "href"):
                self.urls.append(value)


class Portfolio(unittest.TestCase):
    def test_persian_name(self):
        html = Path("fa.html").read_text(encoding="utf-8")
        self.assertEqual(html.count("امیرمسعود آشوری"), 3)

    def test_links(self):
        for name, other in [("index.html", "fa.html"), ("fa.html", "index.html")]:
            page = Page()
            page.feed(Path(name).read_text(encoding="utf-8"))
            self.assertEqual(len(page.ids), len(set(page.ids)))
            self.assertIn(other, page.urls)
            self.assertIn("restore.pdf", page.urls)
            for url in page.urls:
                if url.startswith("#"):
                    self.assertIn(url[1:], page.ids)
                elif not url.startswith("https://"):
                    self.assertTrue(Path(url).is_file(), url)

    def test_assets(self):
        for name in re.findall(r"url\(([^)]+)\)", Path("style.css").read_text()):
            self.assertTrue(Path(name).is_file(), name)
        self.assertTrue(Path("restore.pdf").read_bytes().startswith(b"%PDF-"))


if __name__ == "__main__":
    unittest.main()
