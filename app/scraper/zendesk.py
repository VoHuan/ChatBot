import requests

from app.config import logger

BASE_URL = "https://support.optisigns.com/api/v2/help_center/articles.json"


def fetch_articles(page_url=BASE_URL):
    response = requests.get(page_url, timeout=30)

    response.raise_for_status()

    return response.json()

def fetch_30_articles():
    url = BASE_URL

    articles = []

    while url and len(articles) < 30:

        data = fetch_articles(url)

        articles.extend(data["articles"])

        url = data["next_page"]

    return articles

import json

def save_metadata(articles):

    metadata = []

    for article in articles:

        metadata.append({

            "id": article["id"],

            "title": article["title"],

            "url": article["html_url"],

            "updated_at": article["updated_at"]

        })

    with open("data/metadata.json", "w", encoding="utf-8") as f:

        json.dump(metadata, f, indent=2, ensure_ascii=False)

from pathlib import Path

Path("data/raw").mkdir(parents=True, exist_ok=True)