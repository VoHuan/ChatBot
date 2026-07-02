import json
from pathlib import Path
from venv import logger
from app.openai.client import client

VECTOR_STORE_FILE = Path("data/state/vector_store.json")


def load_vector_store_id():
    if not VECTOR_STORE_FILE.exists():
        return None

    try:
        with open(VECTOR_STORE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        return data.get("vector_store_id")

    except (json.JSONDecodeError, OSError):
        return None
    
def save_vector_store_id(vector_store_id):

    VECTOR_STORE_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        VECTOR_STORE_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            {
                "vector_store_id": vector_store_id
            },
            f,
            indent=4
        )





def get_or_create_vector_store():

    vector_store_id = load_vector_store_id()

    if vector_store_id:

        return vector_store_id

    vector_store = client.vector_stores.create(
        name="OptiBot Knowledge Base"
    )

    save_vector_store_id(vector_store.id)

    return vector_store.id