from pathlib import Path

from app.utils.file import get_slug


def get_markdown_path(article):
    slug = get_slug(article["html_url"])
    return Path(f"data/markdown/{slug}.md")