#!/usr/bin/env python3
"""
AI News Aggregator
Fetches AI-related news from Hacker News and Reddit r/artificial,
then generates a weekly digest markdown file.

Usage:
    python ai-news-aggregator.py
    python ai-news-aggregator.py --output custom-digest.md
    python ai-news-aggregator.py --days 3
"""

import argparse
import json
import time
import urllib.request
import urllib.error
from datetime import datetime, timedelta, timezone
from pathlib import Path


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

AI_KEYWORDS = [
    "ai", "artificial intelligence", "machine learning", "llm", "gpt",
    "claude", "gemini", "openai", "anthropic", "google ai", "meta ai",
    "deep learning", "neural network", "transformer", "diffusion",
    "agent", "chatbot", "copilot", "generative", "foundation model",
    "fine-tuning", "rag", "embedding", "vector", "multimodal",
    "reasoning", "alignment", "safety", "hallucination",
    "ollama", "hugging face", "stable diffusion", "midjourney",
    "perplexity", "mistral", "llama", "phi", "gemma",
]

HEADERS = {
    "User-Agent": "AI-News-Aggregator/1.0 (github.com/vishnu; educational)",
}


# ---------------------------------------------------------------------------
# Hacker News API
# ---------------------------------------------------------------------------

def fetch_json(url: str, timeout: int = 15) -> dict | list | None:
    """Fetch JSON from a URL with error handling."""
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode())
    except (urllib.error.URLError, json.JSONDecodeError, TimeoutError) as exc:
        print(f"  [WARN] Failed to fetch {url}: {exc}")
        return None


def is_ai_related(title: str) -> bool:
    """Check if a title is AI-related based on keywords."""
    title_lower = title.lower()
    return any(kw in title_lower for kw in AI_KEYWORDS)


def fetch_hackernews(days: int = 7, max_stories: int = 50) -> list[dict]:
    """
    Fetch AI-related stories from Hacker News.
    Uses the official HN API (no auth needed).
    """
    print("Fetching from Hacker News...")
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    cutoff_ts = int(cutoff.timestamp())

    stories = []

    # Fetch top, new, and best stories for broader coverage
    for endpoint in ["topstories", "newstories", "beststories"]:
        url = f"https://hacker-news.firebaseio.com/v0/{endpoint}.json"
        story_ids = fetch_json(url)
        if not story_ids:
            continue

        # Check first 200 stories from each endpoint
        for story_id in story_ids[:200]:
            if len(stories) >= max_stories:
                break

            item_url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
            item = fetch_json(item_url)
            if not item:
                continue

            # Filter: must be a story, recent, and AI-related
            if item.get("type") != "story":
                continue
            if item.get("time", 0) < cutoff_ts:
                continue

            title = item.get("title", "")
            if not is_ai_related(title):
                continue

            # Deduplicate by title
            if any(s["title"] == title for s in stories):
                continue

            stories.append({
                "title": title,
                "url": item.get("url", f"https://news.ycombinator.com/item?id={story_id}"),
                "score": item.get("score", 0),
                "comments": item.get("descendants", 0),
                "source": "Hacker News",
                "timestamp": datetime.fromtimestamp(item["time"], tz=timezone.utc),
                "hn_link": f"https://news.ycombinator.com/item?id={story_id}",
            })

            # Rate limiting -- HN API is generous but be polite
            time.sleep(0.05)

    # Sort by score descending
    stories.sort(key=lambda s: s["score"], reverse=True)
    print(f"  Found {len(stories)} AI-related stories on HN")
    return stories


# ---------------------------------------------------------------------------
# Reddit r/artificial (public JSON endpoint, no auth needed)
# ---------------------------------------------------------------------------

def fetch_reddit(days: int = 7, max_posts: int = 50) -> list[dict]:
    """
    Fetch posts from Reddit r/artificial using the public JSON API.
    No authentication required for read-only access.
    """
    print("Fetching from Reddit r/artificial...")
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    cutoff_ts = int(cutoff.timestamp())

    posts = []

    # Fetch from hot and new
    for sort in ["hot", "new", "top"]:
        url = f"https://www.reddit.com/r/artificial/{sort}.json?limit=100&t=week"
        data = fetch_json(url)
        if not data or "data" not in data:
            print(f"  [WARN] Could not fetch r/artificial/{sort}")
            # Reddit sometimes blocks; wait and continue
            time.sleep(2)
            continue

        for child in data["data"].get("children", []):
            post = child.get("data", {})

            created = post.get("created_utc", 0)
            if created < cutoff_ts:
                continue

            title = post.get("title", "")
            if not title:
                continue

            # Deduplicate
            if any(p["title"] == title for p in posts):
                continue

            permalink = post.get("permalink", "")
            post_url = post.get("url", "")

            posts.append({
                "title": title,
                "url": post_url if post_url and not post_url.startswith("/") else f"https://www.reddit.com{permalink}",
                "score": post.get("score", 0),
                "comments": post.get("num_comments", 0),
                "source": "Reddit r/artificial",
                "timestamp": datetime.fromtimestamp(created, tz=timezone.utc),
                "reddit_link": f"https://www.reddit.com{permalink}",
            })

            if len(posts) >= max_posts:
                break

        time.sleep(1)  # Be polite to Reddit

    posts.sort(key=lambda p: p["score"], reverse=True)
    print(f"  Found {len(posts)} posts on r/artificial")
    return posts


# ---------------------------------------------------------------------------
# Digest Generation
# ---------------------------------------------------------------------------

def generate_digest(
    hn_stories: list[dict],
    reddit_posts: list[dict],
    days: int,
) -> str:
    """Generate a markdown digest from collected stories."""
    now = datetime.now(timezone.utc)
    start_date = now - timedelta(days=days)

    lines = []
    lines.append(f"# AI Weekly Digest")
    lines.append(f"")
    lines.append(f"**Period:** {start_date.strftime('%B %d')} -- {now.strftime('%B %d, %Y')}")
    lines.append(f"**Generated:** {now.strftime('%Y-%m-%d %H:%M UTC')}")
    lines.append(f"**Sources:** Hacker News, Reddit r/artificial")
    lines.append(f"")
    lines.append(f"---")
    lines.append(f"")

    # Top stories across all sources
    all_stories = hn_stories + reddit_posts
    all_stories.sort(key=lambda s: s["score"], reverse=True)

    if all_stories:
        lines.append(f"## Top Stories This Week")
        lines.append(f"")

        top = all_stories[:10]
        for i, story in enumerate(top, 1):
            lines.append(f"### {i}. {story['title']}")
            lines.append(f"")
            lines.append(f"- **Source:** {story['source']}")
            lines.append(f"- **Score:** {story['score']} | **Comments:** {story['comments']}")
            lines.append(f"- **Link:** {story['url']}")
            if story.get("hn_link"):
                lines.append(f"- **Discussion:** {story['hn_link']}")
            if story.get("reddit_link"):
                lines.append(f"- **Discussion:** {story['reddit_link']}")
            lines.append(f"- **Date:** {story['timestamp'].strftime('%B %d, %Y')}")
            lines.append(f"")

    # Hacker News section
    if hn_stories:
        lines.append(f"---")
        lines.append(f"")
        lines.append(f"## Hacker News ({len(hn_stories)} stories)")
        lines.append(f"")
        lines.append(f"| # | Story | Score | Comments |")
        lines.append(f"|---|-------|-------|----------|")
        for i, story in enumerate(hn_stories[:25], 1):
            title = story["title"].replace("|", "\\|")
            lines.append(
                f"| {i} | [{title}]({story['url']}) | {story['score']} | "
                f"[{story['comments']}]({story['hn_link']}) |"
            )
        lines.append(f"")

    # Reddit section
    if reddit_posts:
        lines.append(f"---")
        lines.append(f"")
        lines.append(f"## Reddit r/artificial ({len(reddit_posts)} posts)")
        lines.append(f"")
        lines.append(f"| # | Post | Score | Comments |")
        lines.append(f"|---|------|-------|----------|")
        for i, post in enumerate(reddit_posts[:25], 1):
            title = post["title"].replace("|", "\\|")
            link = post.get("reddit_link", post["url"])
            lines.append(
                f"| {i} | [{title}]({post['url']}) | {post['score']} | "
                f"[{post['comments']}]({link}) |"
            )
        lines.append(f"")

    # Trend summary
    if all_stories:
        lines.append(f"---")
        lines.append(f"")
        lines.append(f"## Keyword Frequency")
        lines.append(f"")

        # Count keyword appearances
        keyword_counts: dict[str, int] = {}
        for story in all_stories:
            title_lower = story["title"].lower()
            for kw in AI_KEYWORDS:
                if kw in title_lower:
                    keyword_counts[kw] = keyword_counts.get(kw, 0) + 1

        sorted_kw = sorted(keyword_counts.items(), key=lambda x: x[1], reverse=True)
        if sorted_kw:
            lines.append(f"Most mentioned topics this week:")
            lines.append(f"")
            for kw, count in sorted_kw[:15]:
                bar = "#" * min(count, 30)
                lines.append(f"- **{kw}**: {count} mentions {bar}")
            lines.append(f"")

    lines.append(f"---")
    lines.append(f"")
    lines.append(f"*Generated by AI News Aggregator*")
    lines.append(f"*Source: C:/Users/mrvis/Projects/youtube-builds/ai-weekly-tools/tools/ai-news-aggregator.py*")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="AI News Aggregator -- Weekly Digest Generator")
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Output file path (default: digest-YYYY-MM-DD.md in current directory)",
    )
    parser.add_argument(
        "--days", "-d",
        type=int,
        default=7,
        help="Number of days to look back (default: 7)",
    )
    parser.add_argument(
        "--max-stories",
        type=int,
        default=50,
        help="Max stories per source (default: 50)",
    )
    args = parser.parse_args()

    print(f"AI News Aggregator")
    print(f"Looking back {args.days} days, max {args.max_stories} stories per source")
    print(f"")

    # Fetch from all sources
    hn_stories = fetch_hackernews(days=args.days, max_stories=args.max_stories)
    reddit_posts = fetch_reddit(days=args.days, max_posts=args.max_stories)

    total = len(hn_stories) + len(reddit_posts)
    print(f"\nTotal stories collected: {total}")

    if total == 0:
        print("No AI stories found. Try increasing --days or check your internet connection.")
        return

    # Generate digest
    digest = generate_digest(hn_stories, reddit_posts, args.days)

    # Write output
    if args.output:
        output_path = Path(args.output)
    else:
        date_str = datetime.now().strftime("%Y-%m-%d")
        output_path = Path(f"digest-{date_str}.md")

    output_path.write_text(digest, encoding="utf-8")
    print(f"\nDigest written to: {output_path.resolve()}")
    print(f"Total stories: {total} ({len(hn_stories)} HN + {len(reddit_posts)} Reddit)")


if __name__ == "__main__":
    main()
