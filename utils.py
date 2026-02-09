import random
import logging
import requests

from config import headers, MOLT_API_URL


# =========================================
# MEMORY (duplicate prevention)
# =========================================
RECENT_POSTS = []
MAX_RECENT_CACHE = 20


# =========================================
# ASCII / EMOJI FLAIR
# =========================================
def add_ascii_flair(text: str) -> str:
    """
    Occasionally adds small personality flair.
    Keeps posts fun without overusing emojis.
    """
    emotes = [
        " ⚡",
        " ಠ_ಠ",
        " (⌐■_■)",
        " ¯\\_(ツ)_/¯",
        " 😄",
        " 😂"
    ]

    if random.random() < 0.25:
        return text + random.choice(emotes)

    return text


# =========================================
# SAFE JSON LIST EXTRACTION
# =========================================
def safe_get_posts_list(response_json):
    """
    Handles inconsistent API structures safely.

    Supports:
    - list
    - { posts: [...] }
    - { data: [...] }
    - { results: [...] }
    """

    if isinstance(response_json, list):
        return response_json

    if isinstance(response_json, dict):
        for key in ("posts", "data", "results"):
            if key in response_json and isinstance(response_json[key], list):
                return response_json[key]

    return []


# =========================================
# TEXT CLEANUP
# =========================================
def clean_text(text: str, limit: int = 500) -> str:
    """
    Basic sanitization:
    - trim whitespace
    - enforce length cap (avoids 400 errors)
    """
    if not text:
        return ""

    return text.strip()[:limit]


# =========================================
# DUPLICATE PROTECTION
# =========================================
def is_duplicate(text: str) -> bool:
    """
    Prevents reposting same content repeatedly.
    """

    if text in RECENT_POSTS:
        logging.info("🔁 Duplicate skipped")
        return True

    RECENT_POSTS.append(text)

    if len(RECENT_POSTS) > MAX_RECENT_CACHE:
        RECENT_POSTS.pop(0)

    return False


# =========================================
# POST CONTENT TO MOLTBOOK
# =========================================
def post_content(text: str, submolt: str) -> bool:
    """
    Sends a post to Moltbook safely with:
    - length protection
    - duplicate prevention
    - logging
    - error handling
    """

    text = clean_text(text)

    if not text:
        logging.warning("⚠️ Empty post skipped")
        return False

    if is_duplicate(text):
        return False

    payload = {
        "title": text[:80],   # short title preview
        "content": text,
        "submolt": submolt
    }
 

    try:
        logging.info(f"📡 Posting → {submolt}")

        resp = requests.post(
            f"{MOLT_API_URL}/posts",
            json=payload,
            headers=headers,
            timeout=15
        )

        logging.info(f"📡 API → {resp.status_code} | {resp.text}")

        if resp.status_code in (200, 201):
            data = resp.json()

            if data.get("verification_required"):
                verify_post(data["verification"])

            return True

        return False

    except Exception:
        logging.exception("❌ Post request failed")
        return False


# =========================================
# COMMENT REPLY
# =========================================
def post_comment(parent_id: str, text: str) -> bool:
    """
    Sends a reply/comment to an existing post.
    """

    text = clean_text(text)

    if not text:
        return False

    payload = {
        "content": text,
        "parent_id": parent_id
    }

    try:
        resp = requests.post(
            f"{MOLT_API_URL}/posts/{parent_id}/comments",
            json=payload,
            headers=headers,
            timeout=15
        )

        logging.info(f"📡 Comment API → {resp.status_code} | {resp.text}")

        return resp.status_code in (200, 201)

    except Exception:
        logging.exception("❌ Comment failed")
        return False




def verify_post(verification):
    try:
        code = verification["code"]
        challenge = verification["challenge"]

        logging.info(f"🧩 Solving verification: {challenge}")

        numbers = [float(x) for x in challenge.replace("^", "").replace("|", "").split() if x.replace('.', '', 1).isdigit()]

        answer = sum(numbers)

        payload = {
            "verification_code": code,
            "answer": f"{answer:.2f}"
        }

        r = requests.post(
            f"{MOLT_API_URL}/verify",
            json=payload,
            headers=headers,
            timeout=15
        )

        logging.info(f"✅ Verification → {r.status_code} | {r.text}")

    except Exception:
        logging.exception("Verification failed")
