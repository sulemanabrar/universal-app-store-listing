"""Create privacy_policy.txt from privacy_policy.html."""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

FOLDER = Path("store_listing/privacy")
BLOCKS = {"p", "div", "section", "header", "footer", "main", "article", "ul",
          "ol", "table", "tr", "h1", "h2", "h3", "h4", "h5", "h6"}
SKIP = {"head", "style", "script"}


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        elif tag == "li":
            self.out.append("\n- ")
        elif tag == "br":
            self.out.append("\n")
        elif tag in BLOCKS:
            self.out.append("\n\n")

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
        elif tag in ("td", "th"):
            self.out.append("  ")
        elif tag in BLOCKS:
            self.out.append("\n\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(re.sub(r"\s+", " ", data))


def main():
    source = FOLDER / "privacy_policy.html"
    if not source.is_file():
        sys.exit(f"ERROR: {source} not found.")
    parser = TextExtractor()
    parser.feed(source.read_text(encoding="utf-8"))
    parser.close()
    text = re.sub(r"[ \t]*\n[ \t]*", "\n", "".join(parser.out))
    text = re.sub(r"\n-\s+", "\n- ", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    target = FOLDER / "privacy_policy.txt"
    target.write_text(text + "\n", encoding="utf-8")
    print(f"Created {target}")


if __name__ == "__main__":
    main()
