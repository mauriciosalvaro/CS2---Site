import json, time, hashlib, re
from pathlib import Path
import feedparser

SOURCES = [s.strip() for s in Path(__file__).with_name("sources.txt").read_text().splitlines() if s.strip() and not s.startswith("#")]
OUT = Path(__file__).resolve().parents[1] / "data" / "news.json"
OUT.parent.mkdir(parents=True, exist_ok=True)

def clean(txt):
    if not txt: return ""
    txt = re.sub(r"<[^>]+>", "", txt)
    return re.sub(r"\s+", " ", txt).strip()

items = []
for url in SOURCES:
    feed = feedparser.parse(url)
    for e in feed.entries[:20]:
        title = clean(getattr(e, "title", ""))
        link = getattr(e, "link", "")
        summary = clean(getattr(e, "summary", ""))[:260]
        published = getattr(e, "published", "") or getattr(e, "updated", "") or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        source = feed.feed.title if hasattr(feed, "feed") and hasattr(feed.feed, "title") else url
        uid = hashlib.md5((title+link).encode()).hexdigest()
        items.append({"id": uid, "title": title, "link": link, "summary": summary, "published": published, "source": source})

# dedup por link/título
seen=set(); dedup=[]
for it in sorted(items, key=lambda x: x["published"], reverse=True):
    key = (it["title"].lower(), it["link"])
    if key in seen: continue
    seen.add(key); dedup.append(it)

data = {"updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "items": dedup[:120]}
OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2))
print(f"Wrote {OUT}")
