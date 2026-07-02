from datetime import datetime

from app.config.logger import log_job_summary
from app.openai.uploader import sync_vector_store
from app.openai.vector_store import get_or_create_vector_store
from app.scraper.markdown_converter import convert_article
from app.scraper.sync import detect_changes, save_hashes
from app.scraper.zendesk import fetch_30_articles
from app.storage.storage import save_article, save_metadata
from app.utils.file import get_slug


def main():
    started_at = datetime.now()

    articles = fetch_30_articles()

    changes = detect_changes(articles)

    # Save metadata
    metadata = []

    for article in articles:
        metadata.append({
            "id": article["id"],
            "title": article["title"],
            "slug": get_slug(article["html_url"]),
            "url": article["html_url"],
            "updated_at": article["updated_at"],
        })

    save_metadata(metadata)

    # Added + Updated
    changed_articles = changes["added"] + changes["updated"]

    for article in changed_articles:
        slug = get_slug(article["html_url"])

        save_article(article, slug)
        convert_article(slug)

    # Upload only if needed
    if changed_articles:
        vector_store_id = get_or_create_vector_store()
        sync_vector_store(
            vector_store_id,
            changed_articles,
        )

    # Save hashes after successful sync
    save_hashes(changes["current_hashes"])

    # Summary
    log_job_summary(
        started_at=started_at,
        fetched=len(articles),
        added=len(changes["added"]),
        updated=len(changes["updated"]),
        skipped=len(changes["skipped"]),
        uploaded=len(changed_articles),
        vector_store_id=get_or_create_vector_store(),
    )


if __name__ == "__main__":
    main()