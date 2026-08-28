import os
from datetime import datetime, timedelta, timezone

from exa_py import Exa


def get_client() -> Exa:
    api_key = os.environ.get("EXA_API_KEY")
    if not api_key:
        raise RuntimeError("EXA_API_KEY not set. Copy .env.example to .env and fill it in.")
    return Exa(api_key)


def search_news(keyword: str, num_results: int = 10, days: int = 14):
    """Search recent news/market content on EXA for a keyword and return results with text content."""
    exa = get_client()
    start_date = (datetime.now(timezone.utc) - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%S.000Z")

    response = exa.search(
        keyword,
        type="auto",
        category="news",
        num_results=num_results,
        start_published_date=start_date,
        contents={"text": {"max_characters": 2000}},
    )
    return response.results
