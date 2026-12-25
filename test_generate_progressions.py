import re
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from unittest.mock import patch

import generate_progressions


class ReferenceParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.rows = []
        self.table_count = 0
        self.scrollable_tables = 0
        self.row = None
        self.cell = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])
        if tag == "div" and attrs.get("class") == "table-scroll":
            self.scrollable_tables += 1
        if tag == "table":
            self.table_count += 1
        if tag == "tr":
            self.row = []
        if tag in ("th", "td"):
            self.cell = []

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if tag in ("th", "td"):
            self.row.append("".join(self.cell).strip())
            self.cell = None
        if tag == "tr":
            self.rows.append(self.row)
            self.row = None


class GenerateProgressionsTests(unittest.TestCase):
    def test_published_page_matches_source_and_regenerates(self):
        source = generate_progressions.SOURCE.read_text(encoding="utf-8")
        published = generate_progressions.OUTPUT.read_text(encoding="utf-8")

        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "reference.html"
            with patch.object(generate_progressions, "OUTPUT", output):
                generate_progressions.main()
            self.assertEqual(published, output.read_text(encoding="utf-8"))

        page = ReferenceParser()
        page.feed(published)
        expected_rows = []
        expected_tables = 0
        for line in source.splitlines():
            if not line.startswith("|"):
                continue
            cells = [cell.strip().replace("`", "") for cell in line.strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                expected_tables += 1
            else:
                expected_rows.append(cells)

        self.assertEqual(page.rows, expected_rows)
        self.assertEqual(page.table_count, expected_tables)
        self.assertEqual(page.scrollable_tables, expected_tables)
        self.assertTrue(any(link.startswith("#") for link in page.links))
        for link in page.links:
            if link.startswith("#"):
                self.assertIn(link[1:], page.ids)

    def test_homepage_links_to_reference(self):
        homepage = ReferenceParser()
        homepage.feed((generate_progressions.ROOT / "public" / "index.html").read_text(encoding="utf-8"))
        self.assertIn("progressions-and-scales.html", homepage.links)


if __name__ == "__main__":
    unittest.main()
