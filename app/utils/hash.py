import hashlib


def calculate_hash(content: str) -> str:
    """
    Calculate SHA-256 hash for a string.

    Args:
        content: The article body/content.

    Returns:
        SHA-256 hash as a hexadecimal string.
    """
    return hashlib.sha256(content.encode("utf-8")).hexdigest()