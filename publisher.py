import os
import re
import html
import requests


def _md_to_telegram_html(text):
    out = []
    for line in text.split("\n"):
        line = html.escape(line, quote=False)

        if line.strip() == "---":
            out.append("")
            continue

        m = re.match(r"^#{1,6}\s+(.*)", line)
        if m:
            title = m.group(1).replace("**", "")
            out.append(f"<b>{title}</b>")
            continue

        line = re.sub(r"^\s*[\*\-]\s+", "• ", line)
        line = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', line)
        line = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", line)
        line = re.sub(r"(?<!\w)\*(.+?)\*(?!\w)", r"<i>\1</i>", line)
        out.append(line)
    return "\n".join(out)


def _split_by_lines(text, limit=3800):
    chunks, current = [], ""
    for line in text.split("\n"):
        if len(current) + len(line) + 1 > limit and current:
            chunks.append(current)
            current = ""
        current += line + "\n"
    if current.strip():
        chunks.append(current)
    return chunks


def send_to_telegram(text):
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    if not token or not chat_id:
        print("ℹ️ Telegram skipped (keys not set in .env)")
        return

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    pretty = _md_to_telegram_html(text)

    for chunk in _split_by_lines(pretty):
        r = requests.post(
            url,
            json={
                "chat_id": chat_id,
                "text": chunk,
                "parse_mode": "HTML",
                "disable_web_page_preview": True,
            },
            timeout=15,
        )
        if r.status_code != 200:
            # HTML fail ho to plain text mein bhej do
            plain = re.sub(r"<[^>]+>", "", chunk)
            r2 = requests.post(url, json={"chat_id": chat_id, "text": plain}, timeout=15)
            if r2.status_code != 200:
                print(f"⚠️ Telegram Error: {r2.text}")
                return
    print("✅ Sent to Telegram successfully!")


def _block(kind, content):
    return {
        "object": "block",
        "type": kind,
        kind: {"rich_text": [{"type": "text", "text": {"content": content[:1900]}}]},
    }


def send_to_notion(title, text):
    token = os.getenv("NOTION_TOKEN")
    db_id = os.getenv("NOTION_DATABASE_ID")
    if not token or not db_id:
        print("ℹ️ Notion skipped (keys not set in .env)")
        return

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28",
    }

    blocks = []
    for p in text.split("\n\n"):
        p = p.strip()
        if not p:
            continue
        if p.startswith("### "):
            blocks.append(_block("heading_3", p[4:]))
        elif p.startswith("## "):
            blocks.append(_block("heading_2", p[3:]))
        elif p.startswith("# "):
            blocks.append(_block("heading_1", p[2:]))
        else:
            blocks.append(_block("paragraph", p))

    payload = {
        "parent": {"database_id": db_id},
        "properties": {"Name": {"title": [{"text": {"content": title}}]}},
        "children": blocks[:90],
    }
    res = requests.post("https://api.notion.com/v1/pages", headers=headers, json=payload, timeout=20)
    if res.status_code == 200:
        print("✅ Published to Notion!")
    else:
        print(f"⚠️ Notion error: {res.text}")
































# import os
# import requests


# def send_to_telegram(text):
#     token = os.getenv("TELEGRAM_BOT_TOKEN")
#     chat_id = os.getenv("TELEGRAM_CHAT_ID")
#     if not token or not chat_id:
#         print("ℹ️ Telegram skipped (keys not set in .env)")
#         return

#     url = f"https://api.telegram.org/bot{token}/sendMessage"
#     # 4096 limit hai, isliye chunks mein bhejo, truncate nahi
#     chunks = [text[i:i + 4000] for i in range(0, len(text), 4000)]
#     for chunk in chunks:
#         r = requests.post(url, json={"chat_id": chat_id, "text": chunk}, timeout=15)
#         if r.status_code != 200:
#             print(f"⚠️ Telegram Error: {r.text}")
#             return
#     print("✅ Sent to Telegram successfully!")


# def _block(kind, content):
#     return {
#         "object": "block",
#         "type": kind,
#         kind: {"rich_text": [{"type": "text", "text": {"content": content[:1900]}}]},
#     }


# def send_to_notion(title, text):
#     token = os.getenv("NOTION_TOKEN")
#     db_id = os.getenv("NOTION_DATABASE_ID")
#     if not token or not db_id:
#         print("ℹ️ Notion skipped (keys not set in .env)")
#         return

#     headers = {
#         "Authorization": f"Bearer {token}",
#         "Content-Type": "application/json",
#         "Notion-Version": "2022-06-28",
#     }

#     blocks = []
#     for p in text.split("\n\n"):
#         p = p.strip()
#         if not p:
#             continue
#         if p.startswith("### "):
#             blocks.append(_block("heading_3", p[4:]))
#         elif p.startswith("## "):
#             blocks.append(_block("heading_2", p[3:]))
#         elif p.startswith("# "):
#             blocks.append(_block("heading_1", p[2:]))
#         else:
#             blocks.append(_block("paragraph", p))

#     payload = {
#         "parent": {"database_id": db_id},
#         "properties": {"Name": {"title": [{"text": {"content": title}}]}},
#         "children": blocks[:90],
#     }
#     res = requests.post("https://api.notion.com/v1/pages", headers=headers, json=payload, timeout=20)
#     if res.status_code == 200:
#         print("✅ Published to Notion!")
#     else:
#         print(f"⚠️ Notion error: {res.text}")