import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

VECTOR_FILES_FILE = Path("data/state/vector_files.json")


def load_vector_files() -> dict[str, Any]:
    """
    Load vector file mappings from disk.

    Returns:
        Dictionary of article_id -> vector metadata.
    """

    if not VECTOR_FILES_FILE.exists():
        return {}

    try:
        with open(VECTOR_FILES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)

    except (json.JSONDecodeError, OSError):
        return {}


def save_vector_files(vector_files: dict[str, Any]) -> None:
    """
    Save vector file mappings to disk.
    """

    VECTOR_FILES_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        VECTOR_FILES_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            vector_files,
            f,
            indent=4,
            ensure_ascii=False
        )


def get_vector_file(
    vector_files: dict[str, Any],
    article_id: int | str
) -> dict[str, Any] | None:
    """
    Get vector file metadata from memory.

    Args:
        vector_files: Loaded vector file mappings.
        article_id: Zendesk article id.

    Returns:
        Metadata dictionary or None.
    """

    return vector_files.get(str(article_id))


def set_vector_file(
    vector_files: dict[str, Any],
    article_id: int | str,
    file_id: str,
    filename: str,
    article_url: str,
    article_updated_at: str
) -> None:
    """
    Create or update vector file metadata in memory.
    """

    vector_files[str(article_id)] = {
        "article": {
            "url": article_url,
            "updated_at": article_updated_at
        },
        "vector": {
            "file_id": file_id,
            "filename": filename,
            "uploaded_at": datetime.now(
                timezone.utc
            ).isoformat()
        }
    }


def remove_vector_file(
    vector_files: dict[str, Any],
    article_id: int | str
) -> None:
    """
    Remove vector file mapping from memory.
    """

    vector_files.pop(str(article_id), None)
