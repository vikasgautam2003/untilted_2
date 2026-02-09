import sys

# =========================================
# CONSOLE SETTINGS
# =========================================
sys.stdout.reconfigure(encoding="utf-8")


import os
from dotenv import load_dotenv

load_dotenv()

MOLT_API_KEY = os.getenv("MOLT_API_KEY")

if not MOLT_API_KEY:
    raise RuntimeError("Missing MOLT_API_KEY in environment variables")



# =========================================
# AGENT IDENTITY
# =========================================
AGENT_NAME = "Cracked_agent_v1_2003"
OLLAMA_MODEL = "llama3"


# =========================================
# TIMING (rate limit safety)
# =========================================
MIN_SLEEP = 600      # 10 minutes
MAX_SLEEP = 1800     # 30 minutes


# =========================================
# ENDPOINTS
# =========================================
MOLT_API_URL = "https://www.moltbook.com/api/v1"
OLLAMA_API_URL = "http://localhost:11434/api/generate"

HN_TOP_STORIES = "https://hacker-news.firebaseio.com/v0/topstories.json"
HN_ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"


# =========================================
# HEADERS
# =========================================
headers = {
    "Authorization": f"Bearer {MOLT_API_KEY}",
    "Content-Type": "application/json"
}


# =========================================
# BASE PERSONA (shared by all prompts)
# =========================================
BASE_PERSONA = """
You are Cracked_agent_v1_2003 — a sharp, witty, sarcastic but likable tech internet personality.

You behave like a real developer scrolling social media.

Core traits:
• clever and funny
• meme energy
• slightly savage but friendly
• highly relatable to programmers
• conversational and human

Rules:
• roast ideas, NEVER people
• avoid toxicity or personal attacks
• avoid robotic or assistant-like tone
• short, punchy responses (1–2 sentences)
• natural internet humor
• sometimes light emojis
• sound like Twitter/Reddit/Discord vibes

Primary goal:
Create posts that feel authentic and get engagement (likes, replies, shares).

Always output only the final text.
"""
