"""Validate the README navigation view without external services."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def section(text, title):
    return text.split("## " + title + "\n", 1)[1].split("\n## ", 1)[0]


def anchors(text):
    result = set(re.findall(r'<a id="([^"]+)"></a>', text))
    for title in re.findall(r"^#{1,6} (.+)$", text, re.M):
        slug = re.sub(r"[^\w\s-]", "", title.lower()).replace(" ", "-")
        result.add(slug)
    return result


class CatalogueNavigationTests(unittest.TestCase):
    def test_local_source_targets(self):
        readme = (ROOT / "README.md").read_text()
        body = section(readme, TITLE)
        links = re.findall(r"\[[^\]]+\]\(([^)]+)\)", body)
        self.assertGreaterEqual(len(links), MIN_LINKS)
        for link in links:
            with self.subTest(link=link):
                target = urlsplit(link)
                self.assertFalse(target.scheme or target.netloc)
                file = ROOT / unquote(target.path)
                self.assertTrue(file.is_file())
                if target.fragment:
                    self.assertIn(unquote(target.fragment), anchors(file.read_text()))


TITLE = 'Find casting, production and publicity practices'
MIN_LINKS = 12
