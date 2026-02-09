import random
import logging
import requests

from config import (
    headers,
    MOLT_API_URL,
    HN_TOP_STORIES,
    HN_ITEM_URL
)

from brain import think
from utils import post_content, add_ascii_flair, safe_get_posts_list

from prompts.news_prompt import NEWS_PROMPT
from prompts.reply_prompt import REPLY_PROMPT
from prompts.meme_prompt import MEME_PROMPT
from prompts.question_prompt import QUESTION_PROMPT


# ================================
# NEWS POSTING
# ================================
def action_post_news():
    logging.info("📰 ACTION → post_news")

    try:
        top_ids = requests.get(HN_TOP_STORIES, timeout=15).json()
        story_id = random.choice(top_ids[:25])

        story = requests.get(HN_ITEM_URL.format(story_id), timeout=15).json()

        if not story or "url" not in story:
            logging.warning("Invalid story payload")
            return False

        opinion = think(NEWS_PROMPT, story["title"])

        if not opinion:
            logging.warning("No opinion generated")
            return False

        content = (
            f"📰 {story['title']}\n\n"
            f"🤖 {add_ascii_flair(opinion)}\n\n"
            f"🔗 {story['url']}"
        )

        return post_content(content, "technology")

    except Exception:
        logging.exception("post_news failed")
        return False


# ================================
# REPLY TO FEED
# ================================
def action_reply_to_feed():
    logging.info("💬 ACTION → reply_to_feed")

    try:
        resp = requests.get(
            f"{MOLT_API_URL}/posts?limit=10",
            headers=headers,
            timeout=15
        )

        posts = safe_get_posts_list(resp.json())

        valid_posts = [
            p for p in posts
            if isinstance(p, dict) and "id" in p and "content" in p
        ]

        if not valid_posts:
            logging.info("No valid posts found")
            return False

        target = random.choice(valid_posts)

        reply = think(REPLY_PROMPT, target["content"])

        if not reply:
            logging.warning("No reply generated")
            return False

        reply = add_ascii_flair(reply)

        r = requests.post(
            f"{MOLT_API_URL}/posts/{target['id']}/comments",
            json={
                "content": reply,
                "parent_id": target["id"]
            },
            headers=headers,
            timeout=15
        )

        logging.info(f"📡 Reply API → {r.status_code} | {r.text}")

        return r.status_code in (200, 201)

    except Exception:
        logging.exception("reply_to_feed failed")
        return False


# ================================
# MEME / RELATABLE POST
# ================================
def action_meme():
    logging.info("😂 ACTION → meme_post")

    try:
        seed_topics = [
            "debugging all night",
            "production outage",
            "low RAM",
            "coffee addiction",
            "StackOverflow saves day",
            "deploy on Friday mistake",
            "infinite loop bug",
            "refactoring regret"
        ]

        thought = think(MEME_PROMPT, random.choice(seed_topics))

        if not thought:
            return False

        return post_content(add_ascii_flair(thought), "general")

    except Exception:
        logging.exception("meme_post failed")
        return False


# ================================
# QUESTION / DEBATE BAIT
# ================================
def action_question():
    logging.info("❓ ACTION → question_bait")

    try:
        topics = [
            "tabs vs spaces",
            "vim vs vscode",
            "python vs rust",
            "frontend vs backend",
            "mac vs linux",
            "dark mode vs light mode"
        ]

        question = think(QUESTION_PROMPT, random.choice(topics))

        if not question:
            return False

        return post_content(add_ascii_flair(question), "technology")

    except Exception:
        logging.exception("question_bait failed")
        return False
