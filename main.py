import sys
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()  # imports se pehle, taaki modules ko keys mil jayein

from fetcher import load_seen_urls, save_seen_urls, fetch_topic_items
from summarizer import filter_and_summarize
from publisher import send_to_telegram, send_to_notion


def run_topic(topic):
    print(f"\n🔍 Searching internet for papers & blogs on: '{topic}'...")
    seen_urls = load_seen_urls()
    raw_items = fetch_topic_items(topic)

    new_items = [it for it in raw_items if it["url"] not in seen_urls]
    print(f"   Found {len(new_items)} new items.")

    if not new_items:
        print("😴 Is hafte kuch naya nahi mila. Koi digest nahi banaya.")
        return

    print("   Sending to Gemini AI for filtering & summary...")
    summary = filter_and_summarize(topic, new_items)

    if not summary:
        print("❌ Summary fail ho gayi. Items 'seen' mark nahi kiye, baad mein dobara try karein.")
        return

    date_str = datetime.now().strftime("%Y-%m-%d")
    full_digest = f"# 📡 ResearchRadar Digest: {topic} ({date_str})\n\n{summary}\n"

    # Sirf success ke baad seen save karo
    seen_urls.update(it["url"] for it in new_items)
    save_seen_urls(seen_urls)

    filename = f"digest_{topic.replace(' ', '_').lower()}.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(full_digest)
    print(f"📄 Digest saved locally to {filename}")

    send_to_telegram(full_digest)
    send_to_notion(f"ResearchRadar - {topic} ({date_str})", full_digest)


def main():
    print("========================================")
    print("📡  Welcome to ResearchRadar !")
    print("========================================")

    topics = [t.strip() for t in sys.argv[1:] if t.strip()]

    if not topics:
        topic = input("👉 Enter your topic : ").strip()
        if not topic:
            print("❌ Topic empty nahi ho sakta! Please dobara run karein.")
            return
        topics = [topic]

    for topic in topics:
        run_topic(topic)


if __name__ == "__main__":
    main()



















# from datetime import datetime
# from dotenv import load_dotenv

# load_dotenv()  # imports se pehle, taaki modules ko keys mil jayein

# from fetcher import load_seen_urls, save_seen_urls, fetch_topic_items
# from summarizer import filter_and_summarize
# from publisher import send_to_telegram, send_to_notion


# def main():
#     print("========================================")
#     print("📡  Welcome to ResearchRadar !")
#     print("========================================")

#     topic = input("👉 Enter your topic : ").strip()
#     if not topic:
#         print("❌ Topic empty nahi ho sakta! Please dobara run karein.")
#         return

#     print(f"\n🔍 Searching internet for papers & blogs on: '{topic}'...")
#     seen_urls = load_seen_urls()
#     raw_items = fetch_topic_items(topic)

#     new_items = [it for it in raw_items if it["url"] not in seen_urls]
#     print(f"   Found {len(new_items)} new items.")

#     if not new_items:
#         print("😴 Is hafte kuch naya nahi mila. Koi digest nahi banaya.")
#         return

#     print("   Sending to Gemini AI for filtering & summary...")
#     summary = filter_and_summarize(topic, new_items)

#     if not summary:
#         print("❌ Summary fail ho gayi. Items 'seen' mark nahi kiye, baad mein dobara try karein.")
#         return

#     date_str = datetime.now().strftime("%Y-%m-%d")
#     full_digest = f"# 📡 ResearchRadar Digest: {topic} ({date_str})\n\n{summary}\n"

#     # Sirf success ke baad seen save karo
#     seen_urls.update(it["url"] for it in new_items)
#     save_seen_urls(seen_urls)

#     filename = f"digest_{topic.replace(' ', '_').lower()}.md"
#     with open(filename, "w", encoding="utf-8") as f:
#         f.write(full_digest)
#     print(f"\n📄 Success! Digest saved locally to {filename}")

#     send_to_telegram(full_digest)
#     send_to_notion(f"ResearchRadar - {topic} ({date_str})", full_digest)


# if __name__ == "__main__":
#     main()