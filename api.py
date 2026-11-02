"""ResearchRadar web API. Run: uvicorn api:app --reload"""
import re
from datetime import datetime
from pathlib import Path
from threading import Lock

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

load_dotenv()
from fetcher import fetch_topic_items, load_seen_urls, save_seen_urls
from summarizer import filter_and_summarize
from publisher import send_to_telegram, send_to_notion

ROOT = Path(__file__).resolve().parent
app = FastAPI(title="ResearchRadar API")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
# Prevent concurrent updates to the shared seen_urls.json.
run_lock = Lock()

class GenerateRequest(BaseModel):
    topic: str = Field(min_length=2, max_length=100)
    publish: bool = False

def clean_topic(topic: str) -> str:
    topic = ' '.join(topic.strip().split())
    if not re.fullmatch(r"[\w .+\-#]+", topic, flags=re.UNICODE):
        raise HTTPException(status_code=422, detail="Topic contains unsupported characters")
    return topic

def slug(topic: str) -> str:
    return re.sub(r'[^a-z0-9]+', '_', topic.lower()).strip('_')

def file_info(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    first = text.splitlines()[0] if text else path.stem
    m = re.match(r'^# .*?ResearchRadar Digest:\s*(.*?)\s*\((\d{4}-\d{2}-\d{2})\)', first)
    topic = m.group(1) if m else path.stem.removeprefix('digest_').replace('_',' ').title()
    date = m.group(2) if m else datetime.fromtimestamp(path.stat().st_mtime).strftime('%Y-%m-%d')
    return {'id':path.stem, 'topic':topic, 'date':date, 'content':text,
            'sources':len(set(re.findall(r'https?://[^)\s>]+',text))),
            'size':len(text)}

@app.get('/')
def index():
    return FileResponse(ROOT / 'static' / 'index.html')

@app.get('/api/health')
def health():
    return {'status':'ok'}

@app.get('/api/digests')
def digests():
    items = [file_info(p) for p in ROOT.glob('digest_*.md') if p.is_file()]
    return sorted(items, key=lambda d:(d['date'],d['topic']),reverse=True)

@app.post('/api/generate')
def generate(payload: GenerateRequest):
    topic = clean_topic(payload.topic)
    if not run_lock.acquire(blocking=False):
        raise HTTPException(status_code=409,detail="A digest is already being generated. Try again shortly.")
    try:
        seen = load_seen_urls()
        found = fetch_topic_items(topic)
        new_items = [it for it in found if it['url'] not in seen]
        if not new_items:
            return {'status':'no_new_items', 'message': 'No new research found in the last 7 days for this topic.', 'topic':topic}
        summary = filter_and_summarize(topic,new_items)
        if not summary:
            raise HTTPException(status_code=502,detail='Gemini could not generate a digest. Check your API key/quota and try again.')
        date = datetime.now().strftime('%Y-%m-%d')
        text = f'# 📡 ResearchRadar Digest: {topic} ({date})\n\n{summary}\n'
        path = ROOT / f'digest_{slug(topic)}.md'
        path.write_text(text,encoding='utf-8')
        seen.update(it['url'] for it in new_items)
        save_seen_urls(seen)
        # Optional external publishing; preserve local digest even if publishing fails.
        warning = None
        if payload.publish:
            try:
                send_to_telegram(text)
                send_to_notion(f'ResearchRadar - {topic} ({date})',text)
            except Exception as exc:
                warning = f'Digest saved; external publishing failed: {exc}'
        return {'status':'created', 'digest':file_info(path), 'new_items':len(new_items), 'warning':warning}
    finally:
        run_lock.release()
