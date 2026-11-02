import os
import json
import arxiv
import requests
import feedparser
from datetime import datetime, timedelta, timezone
from calendar import timegm

HISTORY_FILE = "seen_urls.json"
DAYS_LOOKBACK = 7
MIN_HN_POINTS = 10

# Apne pasand ke feeds yahan add/remove kar sakte ho
RSS_FEEDS = {
    "Hugging Face Blog": "https://huggingface.co/blog/feed.xml",
    "Google AI Blog": "https://blog.google/technology/ai/rss/",
    "Netflix Tech Blog": "https://netflixtechblog.com/feed",
    "Meta Engineering": "https://engineering.fb.com/feed/",
}


def load_seen_urls():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return set(json.load(f))
    except (FileNotFoundError, json.JSONDecodeError):
        return set()


def save_seen_urls(urls):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(sorted(urls), f, indent=2)


def _fetch_arxiv(topic, cutoff):
    items = []
    try:
        client = arxiv.Client(page_size=10, delay_seconds=1, num_retries=1)
        search = arxiv.Search(
            query=f'all:"{topic}"',
            max_results=10,
            sort_by=arxiv.SortCriterion.SubmittedDate,
        )
        for r in client.results(search):
            if r.published >= cutoff:
                items.append({
                    "title": r.title.replace("\n", " "),
                    "url": r.entry_id,
                    "summary": r.summary.replace("\n", " ")[:500],
                    "source": "arXiv",
                })
    except Exception as e:
        print(f"   arXiv error: {str(e)[:80]}")
    return items


def _fetch_hn(topic, cutoff):
    items = []
    try:
        resp = requests.get(
            "https://hn.algolia.com/api/v1/search",
            params={
                "query": topic,
                "tags": "story",
                "numericFilters": f"created_at_i>{int(cutoff.timestamp())},points>{MIN_HN_POINTS}",
                "hitsPerPage": 10,
            },
            timeout=10,
        )
        resp.raise_for_status()
        for hit in resp.json().get("hits", []):
            url = hit.get("url") or f"https://news.ycombinator.com/item?id={hit.get('objectID')}"
            items.append({
                "title": hit.get("title") or "No Title",
                "url": url,
                "summary": (hit.get("story_text") or f"Hacker News discussion ({hit.get('points', 0)} points).")[:500],
                "source": "Hacker News",
            })
    except Exception as e:
        print(f"   Hacker News error: {str(e)[:80]}")
    return items


def _fetch_rss(topic, cutoff):
    items = []
    keywords = [w.lower() for w in topic.split()]
    for name, feed_url in RSS_FEEDS.items():
        try:
            resp = requests.get(feed_url, timeout=8, headers={"User-Agent": "ResearchRadar/1.0"})
            feed = feedparser.parse(resp.content)
            for e in feed.entries:
                if getattr(e, "published_parsed", None):
                    published = datetime.fromtimestamp(timegm(e.published_parsed), tz=timezone.utc)
                    if published < cutoff:
                        continue
                text = f"{e.get('title', '')} {e.get('summary', '')}".lower()
                if not any(k in text for k in keywords):
                    continue
                items.append({
                    "title": e.get("title", "No Title"),
                    "url": e.get("link", ""),
                    "summary": e.get("summary", "")[:500],
                    "source": name,
                })
        except Exception as ex:
            print(f"   RSS skip ({name}): {str(ex)[:60]}")
    return items


def fetch_topic_items(topic_name):
    cutoff = datetime.now(timezone.utc) - timedelta(days=DAYS_LOOKBACK)
    all_items = (
        _fetch_arxiv(topic_name, cutoff)
        + _fetch_hn(topic_name, cutoff)
        + _fetch_rss(topic_name, cutoff)
    )

    # Same run ke andar duplicates hatao
    unique, seen = [], set()
    for it in all_items:
        if it["url"] and it["url"] not in seen:
            seen.add(it["url"])
            unique.append(it)
    return unique