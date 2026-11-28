<div align="center">🔎 ResearchRadar
Your research, minus the endless tabs.
Discover research and tech updates from multiple sources, then turn them into focused, AI-powered digests with Google Gemini.

Features · How it works · Setup · Screenshots
</div>✨ What it does
- 🌐 Collects research from arXiv, Hacker News, and RSS feeds.
- 🧠 Summarizes with Gemini to turn collected links into readable research digests.
- 🎯 Works by topic — generate a digest around what you're curious about.
- 📚 Keeps your digests as Markdown files so you can revisit them.
- ♻️ Tracks seen URLs to help avoid processing the same links again.
- 📤 Optional publishing to Telegram and Notion.
⚙️ Built with
Python · FastAPI · HTML · CSS · JavaScript · Google Gemini API

Research sources: arXiv · Hacker News · RSS
🔄 How it works
```mermaid
flowchart LR
    A[Choose a topic] --> B[FastAPI]
    B --> C[Fetch research]
    C --> D[Check seen URLs]
    D --> E[Gemini summarizes]
    E --> F[Save Markdown digest]
    F --> G[View on dashboard]
```
🚀 Get started
1. Clone the project
git clone https://github.com/Rohit-Palawat/ResearchRadar.git
cd ResearchRadar
2. Install dependencies
python -m pip install -r requirements.txt
3. Add your API key

Create a .env file in the project root:
GEMINI_API_KEY=your_gemini_api_key

# Optional integrations
TELEGRAM_BOT_TOKEN=
TELEGRAM_CHAT_ID=
NOTION_TOKEN=
NOTION_DATABASE_ID=
Keep your .env private. Never commit API keys or tokens.

4. Run ResearchRadar
python -m uvicorn api:app --host 0.0.0.0 --port 8000 --reload
Open http://127.0.0.1:8000 in your browser.
GitHub Codespaces: Once the server is running, open the Ports tab and launch port 8000 in your browser.

🖼️ Take a look
Add your app screenshots to a screenshots/ folder and update the image paths below.
Dashboard	Generated digest
	


Topic generation



🧩 Project files
File	What it does
api.py	FastAPI backend
main.py	Main application module
fetcher.py	Collects research content
summarizer.py	Generates Gemini summaries
publisher.py	Telegram / Notion publishing
static/	Dashboard frontend
seen_urls.json	Previously seen URLs
digest_*.md	Saved research digests


🌱 What's next?
Some ideas for future versions: more research sources, smarter filtering, scheduled digests, and richer search.
🤝 Contributing
Found a bug or have an idea? Fork the repo, create a branch, make your changes, and open a pull request.
📄 License
No license has been specified yet. Add a LICENSE file if you plan to distribute the project as open source.
<div align="center">Less searching. More discovering.
</div>
