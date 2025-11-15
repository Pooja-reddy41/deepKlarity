import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
import re

def is_wikipedia_url(url: str) -> bool:
    try:
        p = urlparse(url)
        return "wikipedia.org" in p.netloc
    except Exception:
        return False

def scrape_wikipedia(url: str) -> dict:
    if not is_wikipedia_url(url):
        raise ValueError("Only wikipedia.org URLs are accepted.")

    resp = requests.get(url, timeout=15)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    title_tag = soup.find(id="firstHeading")
    title = title_tag.get_text(strip=True) if title_tag else None

    content = soup.find(id="mw-content-text") or soup.find("article") or soup.find("body")
    if content is None:
        raise ValueError("Could not find article content on page.")

    for el in content.select(".reference, sup, table, .mw-editsection, .navbox, .infobox, .thumb, script, style"):
        el.decompose()

    texts = []
    for child in content.children:
        if getattr(child, "name", None) in ("p", "h2", "h3", "h4", "h5"):
            txt = child.get_text(separator=" ", strip=True)
            if txt:
                texts.append(txt)

    joined = "\n\n".join(texts)
    joined = re.sub(r"\[\d+\]", "", joined)
    joined = re.sub(r"\s+\n", "\n", joined)
    joined = re.sub(r"\n{3,}", "\n\n", joined).strip()

    return {"title": title, "text": joined}
