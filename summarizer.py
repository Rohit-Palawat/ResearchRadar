import os
import json
import time
from google import genai
from google.genai import types

# ===== Model yahan change karo =====
MODEL = "gemini-flash-lite-latest"
# ===================================

RETRIES = 2
TIMEOUT_SEC = 60
MAX_ITEMS = 15

PROMPT = """You are a research analyst writing a weekly digest on the topic: "{topic}".

Below are candidate items (JSON). Do this:
1. Drop low-quality, off-topic, clickbait or near-duplicate items.
2. Group what remains into 2-4 themes.
3. For each theme, explain what actually CHANGED this week (new results, releases, shifts), not generic background.
4. Keep the source URL for every item you mention, in markdown link form.
5. Finish with a short "Worth reading first" section (max 3 items).
Be concise. If nothing is worth including, say so in one line.

Items:
{items}
"""


def filter_and_summarize(topic, items):
    if not items:
        return None

    items = items[:MAX_ITEMS]
    client = genai.Client(
        api_key=os.getenv("GEMINI_API_KEY"),
        http_options=types.HttpOptions(timeout=TIMEOUT_SEC * 1000),  # milliseconds
    )
    prompt = PROMPT.format(topic=topic, items=json.dumps(items, ensure_ascii=False))

    print(f"   🤖 Model: {MODEL} ({len(items)} items)")

    for attempt in range(RETRIES):
        start = time.time()
        try:
            resp = client.models.generate_content(model=MODEL, contents=prompt)
            if resp.text:
                print(f"   ✅ Summary ban gayi! ({time.time() - start:.1f}s)")
                return resp.text.strip()
        except Exception as e:
            msg = str(e)
            if "404" in msg or "NOT_FOUND" in msg:
                print(f"   ❌ Model '{MODEL}' nahi mila. MODEL ka naam badlo.")
                return None
            if "429" in msg or "RESOURCE_EXHAUSTED" in msg:
                print(f"   ❌ '{MODEL}' ka quota khatam hai. MODEL badlo ya thodi der ruko.")
                return None
            print(f"   ⚠️ Attempt {attempt + 1}/{RETRIES} fail ({time.time() - start:.0f}s): {msg[:100]}")
            if attempt < RETRIES - 1:
                time.sleep(5)

    print("   ❌ Summary nahi bani. Thodi der baad dobara chalao ya MODEL badlo.")
    return None