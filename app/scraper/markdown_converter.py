from pathlib import Path
from bs4 import BeautifulSoup
from markdownify import markdownify

RAW_DIR = Path("data/raw")
MARKDOWN_DIR = Path("data/markdown")

BASE_URL = "https://support.optisigns.com"

MARKDOWN_DIR.mkdir(parents=True, exist_ok=True)


def clean_html(html):

    soup = BeautifulSoup(html, "html.parser")

    for tag in soup(["script", "style"]):
        tag.decompose()

    for a in soup.find_all("a", href=True):

        if a["href"].startswith("/"):

            a["href"] = BASE_URL + a["href"]

    return str(soup)


def convert_article(slug):

    html_file = RAW_DIR / f"{slug}.html"

    md_file = MARKDOWN_DIR / f"{slug}.md"

    html = html_file.read_text(
        encoding="utf-8"
    )

    markdown = markdownify(
        clean_html(html),
        heading_style="ATX"
    )

    md_file.write_text(
        markdown,
        encoding="utf-8"
    )