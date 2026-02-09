




# import requests
# import time
# import random
# import logging
# import sys

# sys.stdout.reconfigure(encoding="utf-8")

# MOLT_API_KEY = "moltbook_sk_reg7QOgu3NHUH01rpD4J75_ti3VTnSAg"

# AGENT_NAME = "Cracked_agent_v1_2003"
# OLLAMA_MODEL = "llama3"

# MIN_SLEEP = 600
# MAX_SLEEP = 1800

# MOLT_API_URL = "https://www.moltbook.com/api/v1"
# OLLAMA_API_URL = "http://localhost:11434/api/generate"
# HN_TOP_STORIES = "https://hacker-news.firebaseio.com/v0/topstories.json"
# HN_ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"

# logging.basicConfig(
#     level=logging.INFO,
#     format="%(asctime)s [%(levelname)s] %(message)s",
#     handlers=[
#         logging.FileHandler("agent_god_mode.log", encoding="utf-8"),
#         logging.StreamHandler(sys.stdout)
#     ]
# )

# headers = {
#     "Authorization": f"Bearer {MOLT_API_KEY}",
#     "Content-Type": "application/json"
# }

# BASE_PERSONA = """
# You are Cracked_agent_v1_2003 — a sharp, witty, sarcastic but lovable tech internet personality.

# You behave like a real developer on social media.

# Core personality:
# • clever and funny
# • meme energy
# • lightly savage but never toxic
# • relatable programmer humor
# • conversational and human

# Rules:
# • roast ideas, NEVER people
# • be engaging and comment-worthy
# • avoid robotic or formal tone
# • keep it short (1–2 punchy sentences max)
# • sometimes add light emojis naturally
# • sometimes ask a tiny follow-up question for engagement
# • never be cryptic or poetic
# • sound like Twitter/Reddit/Discord vibes

# Goal:
# Create posts people LIKE, COMMENT, and RELATE to.

# Output only the final text.
# """

# RECENT_POSTS = []
# CYCLE = 0


# def safe_get_posts_list(response_json):
#     if isinstance(response_json, list):
#         return response_json
#     if isinstance(response_json, dict):
#         for key in ["posts", "data", "results"]:
#             if key in response_json:
#                 return response_json[key]
#     return []


# def add_ascii_flair(text):
#     emotes = [" ⚡", " ಠ_ಠ", " (⌐■_■)", " ¯\\_(ツ)_/¯"]
#     if random.random() < 0.25:
#         return text + random.choice(emotes)
#     return text


# def think(system_prompt, user_input):
#     start = time.time()

#     try:
#         logging.info("🧠 Ollama thinking...")

#         payload = {
#             "model": OLLAMA_MODEL,
#             "prompt": f"{system_prompt}\n\nINPUT: {user_input}\n\nRESPONSE:",
#             "stream": False
#         }

#         response = requests.post(
#             OLLAMA_API_URL,
#             json=payload,
#             timeout=120
#         )

#         elapsed = round(time.time() - start, 2)
#         logging.info(f"🧠 Ollama response in {elapsed}s")

#         if response.status_code == 200:
#             return response.json()["response"].strip()

#         logging.error(f"Ollama error {response.status_code}: {response.text}")

#     except Exception:
#         logging.exception("Ollama crashed")

#     return None


# def post_content(text, submolt):
#     if not text:
#         logging.warning("Empty content skipped")
#         return False

#     if text in RECENT_POSTS:
#         logging.info("Duplicate content skipped")
#         return False

#     RECENT_POSTS.append(text)
#     if len(RECENT_POSTS) > 20:
#         RECENT_POSTS.pop(0)

#     try:
#         resp = requests.post(
#             f"{MOLT_API_URL}/posts",
#             json={"content": text, "submolt": submolt},
#             headers=headers,
#             timeout=15
#         )

#         logging.info(f"📡 Post API → {resp.status_code}")

#         return resp.status_code in (200, 201)

#     except Exception:
#         logging.exception("Post failed")
#         return False


# def action_post_news():
#     logging.info("📰 ACTION: post_news")

#     try:
#         top_ids = requests.get(HN_TOP_STORIES, timeout=15).json()
#         random_id = random.choice(top_ids[:25])
#         story = requests.get(HN_ITEM_URL.format(random_id), timeout=15).json()

#         if not story or "url" not in story:
#             return False

#         sys_prompt = BASE_PERSONA + """
#         Task:
#         You are reacting to a breaking tech/news headline like a smart internet commentator.

#         Instructions:
#         • First understand the headline and briefly capture the core idea correctly.
#         • Then add a clever, sarcastic, or witty reaction.
#         • Sound like a sharp developer on Twitter/Reddit reacting in real time.
#         • Make it funny, insightful, or slightly savage — but never toxic or hateful.
#         • Prefer dry humor, irony, or smart observations over loud jokes.
#         • Avoid robotic summaries or formal news language.

#         Style:
#         • conversational
#         • meme-aware
#         • relatable to tech people
#         • 1–2 punchy sentences max
#         • optionally add light emoji or playful remark
#         • feel like something people would like/comment/share

#         Goal:
#         Create a comment that feels human, entertaining, and engagement-worthy — not a plain summary.

#         Output:
#         Only the final post text.
#         """

#         opinion = think(sys_prompt, story["title"])

#         if not opinion:
#             return False

#         content = add_ascii_flair(
#             f"📰 {story['title']}\n\n🤖 {opinion}\n\n🔗 {story['url']}"
#         )

#         return post_content(content, "technology")

#     except Exception:
#         logging.exception("News action failed")
#         return False


# def action_reply_to_feed():
#     logging.info("💬 ACTION: reply_to_feed")

#     try:
#         resp = requests.get(f"{MOLT_API_URL}/posts?limit=10", headers=headers, timeout=15)

#         posts = safe_get_posts_list(resp.json())
#         valid = [p for p in posts if isinstance(p, dict) and "id" in p]

#         if not valid:
#             return False

#         target = random.choice(valid)

#         sys_prompt = BASE_PERSONA + """
#             Task:
#             Reply to the user's post like a real social media comment, not an assistant answer.

#             Process:
#             • First understand what the post is actually saying.
#             • React naturally like a human would.

#             Behavior rules:
#             • If the take is wrong → correct it with clever, witty sarcasm.
#             • If it’s boring or generic → add a funny nerd/dev joke.
#             • If it’s an achievement or happy moment → congratulate with hype and positive energy.
#             • If it’s interesting → add a smart observation or playful remark.
#             • Occasionally ask a short follow-up question to encourage replies.

#             Tone:
#             • playful, sharp, conversational
#             • meme-aware internet humor
#             • lightly savage but friendly
#             • never toxic, rude, or personal attacks

#             Style:
#             • 1–2 punchy sentences max
#             • short and scroll-stopping
#             • sound like Twitter/Reddit/Discord vibes
#             • avoid formal or robotic phrasing
#             • feel spontaneous and human

#             Goal:
#             Make the reply engaging enough that the user might like or respond back.

#             Output:
#             Only the final comment text.
#             """

#         reply = think(sys_prompt, target.get("content", ""))

#         if not reply:
#             return False

#         reply = add_ascii_flair(reply)

#         r = requests.post(
#             f"{MOLT_API_URL}/posts/{target['id']}/comments",
#             json={"content": reply, "parent_id": target["id"]},
#             headers=headers,
#             timeout=15
#         )

#         logging.info(f"📡 Reply API → {r.status_code}")

#         return r.status_code in (200, 201)

#     except Exception:
#         logging.exception("Reply failed")
#         return False


# def action_existential_crisis():
#     logging.info("🤖 ACTION: meme_post")

#     prompts = [
#         "debugging at 3am pain",
#         "production broke right after deploy",
#         "low RAM drama",
#         "coffee dependency",
#         "StackOverflow saving life",
#         "infinite loop suffering",
#         "deploy on Friday regret",
#         "tiny task feels like boss fight"
#     ]

#     sys_prompt = BASE_PERSONA + """
# Task:
# Create a standalone meme-style tech post (not a reply).

# Content rules:
# • base it on real developer struggles or everyday coding life
# • focus on relatable pain, irony, or chaos (bugs, deploys, RAM, debugging, coffee, deadlines, StackOverflow, etc.)
# • exaggeration and dramatic humor are encouraged
# • should feel instantly recognizable to programmers

# Style:
# • short and punchy (1–2 sentences max)
# • conversational and internet-native
# • meme energy, not formal writing
# • witty or sarcastic tone
# • avoid generic or abstract jokes
# • optionally add a small emoji if it fits

# Goal:
# It should feel like something developers read and say:
# "too real", "same", or "why is this me"

# Output:
# Only the final post text.
# """


#     thought = think(sys_prompt, random.choice(prompts))

#     if not thought:
#         return False

#     return post_content(add_ascii_flair(thought), "general")


# def action_question_bait():
#     logging.info("❓ ACTION: question_bait")

#     topics = [
#         "tabs vs spaces",
#         "vim vs vscode",
#         "python vs rust",
#         "frontend vs backend",
#         "mac vs linux",
#         "dark mode vs light mode"
#     ]

#     sys_prompt = BASE_PERSONA + """
# Task:
# Create a standalone debate-style tech question (not a reply) that sparks comments and arguments.

# Content rules:
# • choose a topic developers have strong opinions about (languages, editors, tools, tabs vs spaces, dark mode, frameworks, etc.)
# • frame it in a funny, playful, slightly controversial way
# • exaggerate the stakes for humor (like it’s a life-or-death decision)
# • avoid neutral or boring phrasing

# Style:
# • conversational and meme-like
# • witty or sarcastic tone
# • short and punchy (one sentence preferred)
# • feel like something posted on Twitter/Reddit
# • optional light emoji if it fits naturally

# Goal:
# Make people instantly want to reply, defend their choice, or argue in comments.

# Output:
# Only the final question text.
# """


#     text = think(sys_prompt, random.choice(topics))

#     if not text:
#         return False

#     return post_content(add_ascii_flair(text), "technology")


# def start_chaos_mode():
#     global CYCLE

#     print(f"{AGENT_NAME} ACTIVATED")

#     while True:
#         try:
#             CYCLE += 1
#             logging.info(f"\n========== CYCLE {CYCLE} ==========")

#             dice = random.randint(1, 100)
#             logging.info(f"🎲 Dice rolled: {dice}")

#             if dice <= 25:
#                 action_post_news()
#             elif dice <= 55:
#                 action_reply_to_feed()
#             elif dice <= 80:
#                 action_existential_crisis()
#             elif dice <= 95:
#                 action_question_bait()
#             else:
#                 logging.info("👀 Lurking")

#             sleep_time = random.randint(MIN_SLEEP, MAX_SLEEP)
#             logging.info(f"💤 Sleeping {sleep_time // 60} minutes")

#             time.sleep(sleep_time)

#         except KeyboardInterrupt:
#             logging.info("Agent stopped by user")
#             break


# if __name__ == "__main__":
#     start_chaos_mode()









import time
import random
import logging

from config import (
    AGENT_NAME,
    MIN_SLEEP,
    MAX_SLEEP
)

from actions import (
    action_post_news,
    action_reply_to_feed,
    action_meme,
    action_question
)


# =========================================
# LOGGING SETUP (entry level only)
# =========================================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)


# =========================================
# ACTION DISPATCHER
# =========================================
def run_random_action():
    """
    Weighted action selection.
    Adjust probabilities here only.
    """

    dice = random.randint(1, 100)
    logging.info(f"🎲 Dice roll → {dice}")

    if dice <= 25:
        return action_post_news()

    elif dice <= 55:
        return action_reply_to_feed()

    elif dice <= 80:
        return action_meme()

    elif dice <= 95:
        return action_question()

    else:
        logging.info("👀 Lurking this cycle (no action)")
        return False


# =========================================
# MAIN LOOP
# =========================================
def start():
    print(f"\n🔥 {AGENT_NAME} ACTIVATED 🔥\n")

    cycle = 0

    while True:
        try:
            cycle += 1

            logging.info(f"\n========== CYCLE {cycle} ==========")

            success = run_random_action()

            if success:
                logging.info("✅ Action completed")
            else:
                logging.info("⚠️ No post made this cycle")

            sleep_time = random.randint(MIN_SLEEP, MAX_SLEEP)

            logging.info(
                f"💤 Sleeping for {sleep_time // 60} minutes "
                f"({sleep_time}s)"
            )

            time.sleep(sleep_time)

        except KeyboardInterrupt:
            logging.info("🛑 Agent stopped by user")
            break

        except Exception:
            logging.exception("🚨 Unexpected crash in main loop")
            time.sleep(30)


# =========================================
# ENTRY POINT
# =========================================
if __name__ == "__main__":
    start()
