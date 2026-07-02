from pathlib import Path

#from openai import OpenAI

from app.config.logger import logger
from app.openai.client import client
from app.openai.vector_files import (
    load_vector_files,
    save_vector_files,
    get_vector_file,
    set_vector_file,
)
from app.utils.markdown import get_markdown_path

def upload_file(
    vector_store_id: str,
    markdown_path: Path,
):
    with open(markdown_path, "rb") as f:

        uploaded_file = client.files.create(
            file=f,
            purpose="assistants",
        )

    vector_file = client.vector_stores.files.create(
        vector_store_id=vector_store_id,
        file_id=uploaded_file.id,
        chunking_strategy={
            "type": "static",
            "static": {
                "max_chunk_size_tokens": 1200,
                "chunk_overlap_tokens": 400,
            },
        },
    )

    client.vector_stores.files.poll(
        vector_store_id=vector_store_id,
        file_id=uploaded_file.id,
    )

    return uploaded_file

def delete_file(file_id: str):
    client.files.delete(file_id)

def upload_articles(
    articles: list,
    vector_store_id: str,
    vector_files: dict,
):
    for article in articles:

        article_id = article["id"]

        markdown_path = get_markdown_path(article)

        if not markdown_path.exists():
            continue

        old_vector = get_vector_file(
            vector_files,
            article_id,
        )
        try:
            uploaded_file = upload_file(
                vector_store_id,
                markdown_path,
            )

            if old_vector:

                delete_file(
                    old_vector["vector"]["file_id"]
                )

            set_vector_file(
                vector_files=vector_files,
                article_id=article_id,
                file_id=uploaded_file.id,
                filename=markdown_path.name,
                article_url=article["html_url"],
                article_updated_at=article["updated_at"],
            )

        except Exception as ex:

            logger.info(f"Error occurred while processing article {article_id}: {ex}")

            raise

        

        

def sync_vector_store(
    vector_store_id: str,
    changed_articles: list
):
    """
    Sync local markdown files to OpenAI Vector Store.
    """

    vector_files = load_vector_files()

    upload_articles(
        changed_articles,
        vector_store_id,
        vector_files,
    )

    save_vector_files(
        vector_files
    )



