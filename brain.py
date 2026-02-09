import time
import logging
import requests

from config import OLLAMA_MODEL, OLLAMA_API_URL


# =========================================
# LLM BRAIN (Ollama wrapper)
# =========================================
def think(system_prompt: str, user_input: str, retries: int = 2):
    """
    Sends prompt to Ollama and returns generated text.

    Features:
    - timing logs
    - retries on failure
    - timeout protection
    - safe return (never crashes caller)
    """

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": f"{system_prompt}\n\nINPUT: {user_input}\n\nRESPONSE:",
        "stream": False
    }

    for attempt in range(retries + 1):
        start = time.time()

        try:
            logging.info(f"🧠 Ollama thinking (attempt {attempt + 1})")

            response = requests.post(
                OLLAMA_API_URL,
                json=payload,
                timeout=120
            )

            elapsed = round(time.time() - start, 2)

            logging.info(f"🧠 Ollama responded in {elapsed}s")

            if response.status_code == 200:
                text = response.json().get("response", "").strip()

                if text:
                    return text

                logging.warning("⚠️ Ollama returned empty text")
                return None

            logging.error(
                f"❌ Ollama HTTP {response.status_code}: {response.text}"
            )

        except requests.exceptions.Timeout:
            logging.warning("⏳ Ollama timeout — retrying...")

        except Exception:
            logging.exception("❌ Ollama crashed unexpectedly")

        time.sleep(2)

    logging.error("🚨 Ollama failed after retries")
    return None
