import json
from pathlib import Path

RAW_DIR = Path("data/raw")

RAW_DIR.mkdir(parents=True, exist_ok=True)


def save_article(article, slug):

    filepath = RAW_DIR / f"{slug}.html"

    filepath.write_text(
        article["body"],
        encoding="utf-8"
    )


def save_metadata(metadata):

    with open(
        "data/metadata.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            metadata,
            f,
            indent=2,
            ensure_ascii=False
        )