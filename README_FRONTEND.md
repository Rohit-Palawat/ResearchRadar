# ResearchRadar Web Dashboard

A responsive dashboard for your existing ResearchRadar Python project.

## Run locally

1. Open this folder in VS Code (or a terminal).
2. Install packages: `python -m pip install -r requirements.txt`
3. Copy your **original** `.env` file into this folder. (The downloaded ZIP intentionally excludes secret keys.) Or copy `.env.example` to `.env` and add your Gemini API key.
4. Start the web server: `python -m uvicorn api:app --reload`
5. Visit **http://127.0.0.1:8000** in your browser.

Do not open `static/index.html` using a `file://` URL; it needs the FastAPI server.

## What works
- Read and search saved Markdown digests (including your included sample digests).
- Generate a new digest from a research topic, using your existing arXiv/Hacker News/RSS fetcher and Gemini summarizer.
- Optionally publish generated digests to Telegram and Notion, using your existing credentials.
- Read, copy, and download digests in the browser.

## Notes
- Generating a digest requires internet connectivity and a valid Gemini API key.
- The research fetcher looks back 7 days and skips URLs previously seen across topics, as in your original app.
- Creating a digest may take time while collecting and summarizing sources; the button shows a loading state.
- For local/single-user use only: add authentication, rate limits, background tasks and a database before public deployment.
- `.env` should never be committed or uploaded publicly.
