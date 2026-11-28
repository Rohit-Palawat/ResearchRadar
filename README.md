# ResearchRadar
ResearchRadar is an AI-powered research aggregation and summarization platform. It brings research papers and technology-related updates from sources such as arXiv, Hacker News, and RSS feeds into one place, then uses Google Gemini to turn the collected material into structured, topic-focused research digests.

The goal is to reduce the time spent manually checking multiple sources and reading through large volumes of updates.
Table of Contents
- Features
- Tech Stack
- Project Architecture
- Project Structure
- How It Works
- Getting Started
- Environment Variables
- Running the Application
- API Reference
- Screenshots
- Future Improvements
- Contributing
- License
Features
- Multi-source research aggregation — collects research and technology-related content from arXiv, Hacker News, and configured RSS feeds.
- Topic-based digest generation — generate a research digest around a topic of interest.
- AI-powered summarization — uses Google's Gemini API to summarize collected items.
- Digest dashboard — view previously generated Markdown digests through the web interface.
- Duplicate URL tracking — keeps track of previously seen URLs in seen_urls.json to help avoid processing the same sources repeatedly.
- Markdown storage — saves generated digests as Markdown files.
- Optional publishing integrations — contains support for publishing through Telegram and Notion when the corresponding credentials are configured.
Tech Stack
Area	Technology
Backend	Python, FastAPI
Frontend	HTML, CSS, JavaScript
AI summarization	Google Gemini API
Research sources	arXiv, Hacker News, RSS feeds
Digest storage	Markdown files
Duplicate tracking	JSON file (seen_urls.json)
Optional integrations	Telegram, Notion


The project stores digests as local Markdown files and URL history in a JSON file; a database is not part of the setup described here.

Project Architecture
Main components
File / Directory	Responsibility
api.py	FastAPI application and API layer used by the dashboard.
main.py	Main application/entry-point module for the project.
fetcher.py	Collects content from supported research and technology sources.
summarizer.py	Sends collected content to Gemini and produces summaries.
publisher.py	Handles optional publishing to Telegram and Notion.
static/	Frontend assets for the dashboard, including HTML, CSS, and JavaScript files.
requirements.txt	Python package dependencies.
seen_urls.json	Stores URLs that have already been processed.
digest_*.md	Generated research digests saved in Markdown format.
.env	Local environment variables and API credentials. This file should not be committed.


High-level workflow
```mermaid
flowchart TD
    A[User enters a research topic] --> B[FastAPI application]
    B --> C[Fetcher]
    C --> D[arXiv]
    C --> E[Hacker News]
    C --> F[RSS feeds]
    D --> G[Collected research items]
    E --> G
    F --> G
    G --> H[Check previously seen URLs]
    H --> I[Gemini summarizer]
    I --> J[Generate research digest]
    J --> K[Save digest as Markdown]
    K --> L[Dashboard displays digest]
    J -. Optional .-> M[Publisher]
    M -.-> N[Telegram]
    M -.-> O[Notion]
```
Project Structure
The following is the key project layout:
ResearchRadar/
├── api.py
├── main.py
├── fetcher.py
├── summarizer.py
├── publisher.py
├── requirements.txt
├── seen_urls.json
├── digest_*.md
├── static/
│   ├── app.js
│   └── styles.css
├── .env                  # Create locally; do not commit
├── .env.example          # Optional template for environment variables
└── README.md
The exact contents of static/ and the set of generated digest files may vary as the project evolves.
How It Works
1. Topic input: The user enters a topic through the ResearchRadar dashboard.
2. API request: The frontend sends the request to the FastAPI backend.
3. Content collection: fetcher.py gathers relevant items from arXiv, Hacker News, and RSS feeds.
4. Duplicate check: Previously processed URLs are tracked in seen_urls.json so the application can avoid repeatedly processing known links.
5. AI summarization: summarizer.py sends the collected items to Google's Gemini API and prepares a structured digest.
6. Save the digest: The generated result is stored as a Markdown file.
7. Display: The dashboard can list and display saved digests.
8. Optional publishing: publisher.py can publish content to Telegram or Notion when those integrations are configured.
Getting Started
Prerequisites
- Python installed on your system.
- Git.
- A Google Gemini API key for AI-powered digest generation.
- Optional: Telegram bot credentials and/or a Notion integration if you want to use those publishing integrations.
1. Clone the repository
To clone this fork:
git clone https://github.com/Rohit-Palawat/ResearchRadar.git
cd ResearchRadar
2. Install dependencies
python -m pip install -r requirements.txt
3. Configure environment variables
Create a .env file in the project root and add your own credentials. See Environment Variables below.

Never commit your .env file or share API keys publicly.
Environment Variables
The application reads the following environment variables:
Variable	Required?	Purpose
GEMINI_API_KEY	Required for AI summarization	API key used to access Google Gemini.
TELEGRAM_BOT_TOKEN	Optional	Telegram bot token for publishing.
TELEGRAM_CHAT_ID	Optional	Destination chat/channel identifier for Telegram publishing.
NOTION_TOKEN	Optional	Notion integration token.
NOTION_DATABASE_ID	Optional	Notion database identifier used for publishing.


Example .env template:
GEMINI_API_KEY=your_gemini_api_key

# Optional: Telegram publishing
TELEGRAM_BOT_TOKEN=
TELEGRAM_CHAT_ID=

# Optional: Notion publishing
NOTION_TOKEN=
NOTION_DATABASE_ID=
Use your own credentials in your local .env file. Do not put real secrets in this README or in .env.example.
Running the Application
From the project root, start the FastAPI server:
python -m uvicorn api:app --host 0.0.0.0 --port 8000 --reload
Open the application at:
http://127.0.0.1:8000
Running in GitHub Codespaces
1. Open the repository in GitHub Codespaces.
2. Open the integrated terminal at the project root.
3. Install dependencies and configure .env as described above.
4. Start the server using the Uvicorn command shown above.
5. Open the Ports tab in Codespaces.
6. Find port 8000 and select Open in Browser.
Stop the development server with Ctrl+C.
API Reference
ResearchRadar uses FastAPI to serve the dashboard and its backend operations. The application includes endpoints for health checking, listing saved digests, and generating a digest.
Method	Endpoint	Purpose
GET	/api/health	Checks whether the API is running.
GET	/api/digests	Retrieves the available saved digests.
POST	/api/generate	Starts digest generation for a submitted topic.


Note: The request body, response fields, and any additional routes should be confirmed against the current api.py implementation before relying on this table as exhaustive API documentation.

Screenshots
Add screenshots of the running application in this section. Replace the placeholders below with image files committed to the repository (for example, in a screenshots/ directory).
Dashboard
<!-- Add a dashboard screenshot at screenshots/dashboard.png -->

Research Digest
<!-- Add a generated digest screenshot at screenshots/research-digest.png -->

Topic-Based Generation
<!-- Add a topic generation screenshot at screenshots/topic-generation.png -->

Future Improvements
Possible future enhancements include:
- Add more research and news sources.
- Provide filters for source, date, and topic.
- Add digest search and richer browsing controls.
- Add configurable scheduling for recurring digests.
- Improve error reporting and retry handling for external APIs.
- Add automated tests for fetching, summarization, and publishing.
- Provide deployment instructions and a hosted demo.
These are ideas for future development, not claims about existing functionality.
Contributing
Contributions, suggestions, and bug reports are welcome.
1. Fork the repository.
2. Create a branch for your change:
   git checkout -b feature/your-feature-name
3. Make your changes and test them.
4. Commit your work:
   git add .
   git commit -m "Describe your changes"
5. Push your branch:
   git push origin feature/your-feature-name
6. Open a Pull Request describing the change.
Please do not commit .env, API keys, tokens, or other sensitive information.
License
No license information has been confirmed for this repository. If you intend to make the project open source, add a LICENSE file and update this section with the selected license.
