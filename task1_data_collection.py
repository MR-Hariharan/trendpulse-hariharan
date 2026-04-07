import requests
import time
import json
import os
from datetime import datetime

# -----------------------------
# CONFIG
# -----------------------------
BASE_URL = "https://hacker-news.firebaseio.com/v0"
HEADERS = {"User-Agent": "TrendPulse/1.0"}

MAX_PER_CATEGORY = 25

# Category keyword mapping
CATEGORIES = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

# -----------------------------
# HELPER FUNCTIONS
# -----------------------------

def fetch_top_story_ids():
    """Fetch top story IDs from HackerNews"""
    try:
        response = requests.get(f"{BASE_URL}/topstories.json", headers=HEADERS)
        response.raise_for_status()
        return response.json()[:500]
    except Exception as e:
        print(f"Error fetching top stories: {e}")
        return []


def fetch_story(story_id):
    """Fetch a single story by ID"""
    try:
        url = f"{BASE_URL}/item/{story_id}.json"
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Failed to fetch story {story_id}: {e}")
        return None


def categorize(title):
    """Assign category based on keywords"""
    if not title:
        return None

    title_lower = title.lower()

    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if keyword in title_lower:
                return category

    return None


# -----------------------------
# MAIN LOGIC
# -----------------------------

def main():
    print("Fetching top stories...")
    story_ids = fetch_top_story_ids()

    collected_data = []
    category_counts = {cat: 0 for cat in CATEGORIES}

    collected_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for story_id in story_ids:
        story = fetch_story(story_id)

        if not story:
            continue

        title = story.get("title", "")
        category = categorize(title)

        if not category:
            continue

        # Check category limit
        if category_counts[category] >= MAX_PER_CATEGORY:
            continue

        # Extract required fields
        data = {
            "post_id": story.get("id"),
            "title": title,
            "category": category,
            "score": story.get("score", 0),
            "num_comments": story.get("descendants", 0),
            "author": story.get("by", ""),
            "collected_at": collected_at
        }

        collected_data.append(data)
        category_counts[category] += 1

        # Stop if all categories are filled
        if all(count >= MAX_PER_CATEGORY for count in category_counts.values()):
            break

        # Sleep ONLY when switching category batches (approximation)
        if sum(category_counts.values()) % 25 == 0:
            time.sleep(2)

    # -----------------------------
    # SAVE FILE
    # -----------------------------
    os.makedirs("data", exist_ok=True)

    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(collected_data, f, indent=4)

    print(f"\nCollected {len(collected_data)} stories. Saved to {filename}")


# -----------------------------
# RUN SCRIPT
# -----------------------------
if __name__ == "__main__":
    main()