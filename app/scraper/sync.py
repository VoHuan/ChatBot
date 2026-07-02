import json
from pathlib import Path

from app.utils.hash import calculate_hash

HASH_FILE = Path("data/state/hashes.json")


def load_hashes() -> dict:
    """
    Load hashes from previous successful sync.
    """

    if not HASH_FILE.exists():
        return {}

    with open(HASH_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_hashes(hashes: dict) -> None:
    """
    Save hashes after pipeline completes successfully.
    """

    HASH_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(HASH_FILE, "w", encoding="utf-8") as f:
        json.dump(
            hashes,
            f,
            indent=4,
            ensure_ascii=False
        )


def detect_changes(articles: list):
    """
    Compare current articles with previous hashes.

    Returns
    -------
    {
        "added": [...],
        "updated": [...],
        "skipped": [...],
        "current_hashes": {...}
    }
    """

    previous_hashes = load_hashes()

    current_hashes = {}

    added = []
    updated = []
    skipped = []

    for article in articles:

        article_id = str(article["id"])

        article_hash = calculate_hash(article["body"])

        current_hashes[article_id] = {
            "hash": article_hash,
            "updated_at": article["updated_at"]
        }

        if article_id not in previous_hashes:

            added.append(article)

            continue

        if previous_hashes[article_id]["hash"] != article_hash:

            updated.append(article)

            continue

        skipped.append(article)

    return {
        "added": added,
        "updated": updated,
        "skipped": skipped,
        "current_hashes": current_hashes
    }