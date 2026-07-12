"""
Web search logic. Unlike the desktop version, this does NOT open a local
browser (the server has none) — instead it returns a search URL that the
frontend JavaScript opens in the user's own browser tab, plus a quick
text summary fetched from DuckDuckGo's free Instant Answer API.
"""

import urllib.parse
import requests


def _quick_answer(query: str) -> str:
    try:
        resp = requests.get(
            "https://api.duckduckgo.com/",
            params={"q": query, "format": "json", "no_redirect": 1, "no_html": 1},
            timeout=5,
        )
        data = resp.json()
    except Exception:
        return ""

    for field in ("AbstractText", "Answer"):
        if data.get(field):
            return data[field]

    related = data.get("RelatedTopics")
    if related:
        first = related[0]
        if isinstance(first, dict) and first.get("Text"):
            return first["Text"]

    return ""


def search_web(query: str):
    """Returns (summary_text, search_url) for the given query."""
    encoded = urllib.parse.quote_plus(query)
    url = f"https://www.google.com/search?q={encoded}"
    summary = _quick_answer(query)
    return summary, url
