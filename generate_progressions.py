#!/usr/bin/env python3
"""Generate the published progressions and scales reference from its Markdown source."""

from pathlib import Path
from xml.etree import ElementTree

import markdown
from markdown.extensions import Extension
from markdown.treeprocessors import Treeprocessor


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "Progressions-and-Scales.md"
OUTPUT = ROOT / "public" / "progressions-and-scales.html"


class ScrollableTables(Treeprocessor):
    def run(self, root):
        for parent in list(root.iter()):
            for index, child in enumerate(list(parent)):
                if child.tag == "table":
                    wrapper = ElementTree.Element(
                        "div",
                        {
                            "class": "table-scroll",
                            "role": "region",
                            "aria-label": "Scrollable table",
                            "tabindex": "0",
                        },
                    )
                    parent.remove(child)
                    wrapper.append(child)
                    parent.insert(index, wrapper)


class TableExtension(Extension):
    def extendMarkdown(self, md):
        md.treeprocessors.register(ScrollableTables(md), "scrollable_tables", 5)


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Progressions and Scales | NoteDrone</title>
<meta name="description" content="Explore NoteDrone's chord progressions, scale hints and music theory reference.">
<style>
  :root {
    --bg: #ffffff; --fg: #1d1d1f; --muted: #6e6e73; --card: #f5f7fb; --border: #e3e7ef;
    --accent: #2f6fde; --accent-soft: #e8f0fd; --code: #eef1f6;
  }
  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #000000; --fg: #f5f5f7; --muted: #a1a1a6; --card: #111317; --border: #23262d;
      --accent: #66b0ff; --accent-soft: #0f2238; --code: #1a1d23;
    }
  }
  * { box-sizing: border-box; }
  body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
         line-height: 1.6; max-width: 860px; margin: 0 auto; padding: 24px 18px 64px;
         background: var(--bg); color: var(--fg); }
  nav { display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; margin: 24px 0; }
  nav a { text-decoration: none; color: var(--accent); background: var(--accent-soft);
          padding: 4px 12px; border-radius: 999px; font-size: 0.9rem; }
  h1 { font-size: 2.4rem; line-height: 1.2; letter-spacing: -0.02em; }
  h2 { font-size: 1.5rem; margin-top: 2.6rem; padding-bottom: 6px; border-bottom: 1px solid var(--border); }
  h3 { font-size: 1.12rem; margin: 1.4rem 0 0.4rem; }
  a { color: var(--accent); }
  code { background: var(--code); padding: 1px 6px; border-radius: 5px; font-size: 0.92em;
         font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }
  blockquote { margin: 1rem 0; padding: 1px 18px; border-left: 4px solid var(--accent);
               background: var(--card); }
  .table-scroll { overflow-x: auto; margin: 12px 0; }
  .table-scroll:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
  table { width: 100%; min-width: max-content; border-collapse: collapse; font-size: 0.95rem; }
  th, td { text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--border); vertical-align: top; }
  th { background: var(--card); }
  footer { margin-top: 3rem; text-align: center; color: var(--muted); font-size: 0.9rem; }
</style>
</head>
<body>
<nav aria-label="Site navigation">
  <a href="index.html">Home</a>
  <a href="support.html">Support</a>
  <a href="privacy-policy.html">Privacy Policy</a>
</nav>
<main>
<!-- Generated from Progressions-and-Scales.md; do not edit this content directly. -->
{content}
</main>
<footer>
  <p><a href="index.html">Home</a> · <a href="support.html">Support</a> ·
  <a href="privacy-policy.html">Privacy Policy</a></p>
</footer>
</body>
</html>
"""


def main():
    source = SOURCE.read_text(encoding="utf-8")
    content = markdown.markdown(source, extensions=["tables", "toc", TableExtension()])
    OUTPUT.write_text(PAGE.replace("{content}", content), encoding="utf-8")


if __name__ == "__main__":
    main()
