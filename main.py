# scraper.py
import os
import re
import requests
import pandas as pd
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from typing import List, Dict

load_dotenv()
SERP_API_KEY = os.getenv("SERPAPI_KEY") or "YOUR_SERPAPI_KEY"

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")

def extract_email_from_website(url: str, timeout: int = 6) -> str:
    """Best-effort: fetch homepage and look for an email address (mailto or regex)."""
    if not url:
        return ""
    try:
        # Normalize scheme
        if url.startswith("//"):
            url = "https:" + url
        if not url.startswith("http"):
            url = "http://" + url
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        resp = requests.get(url, headers=headers, timeout=timeout)
        if resp.status_code != 200:
            return ""
        text = resp.text
        # mailto first
        m = re.search(r"mailto:([A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,})", text, re.I)
        if m:
            return m.group(1)
        found = EMAIL_RE.findall(text)
        return found[0] if found else ""
    except Exception:
        return ""

def scrape_google_maps(niche: str, city: str, limit: int = 20, fetch_email: bool = True) -> pd.DataFrame:
    """
    Use SerpAPI's google_maps engine.
    Returns pandas.DataFrame with columns: Name, Phone, Website, Email, Address, Category.
    """
    if not SERP_API_KEY or SERP_API_KEY == "YOUR_SERPAPI_KEY":
        raise RuntimeError("SERPAPI_KEY not set. Put your key in .env or environment variable SERPAPI_KEY.")

    query = f"{niche} in {city}"
    url = "https://serpapi.com/search"

    params = {
        "engine": "google_maps",
        "q": query,
        "type": "search",
        "api_key": SERP_API_KEY,
    }

    resp = requests.get(url, params=params, timeout=20)
    resp.raise_for_status()
    data = resp.json()

    local_results = data.get("local_results") or data.get("local_results", []) or []
    results: List[Dict] = []

    for place in local_results[:limit]:
        name = place.get("title") or ""
        phone = place.get("phone") or ""
        website = place.get("website") or ""
        address = place.get("address") or ""
        category = place.get("type") or place.get("subtype") or ""

        email = ""
        if fetch_email and website:
            email = extract_email_from_website(website)

        results.append({
            "Name": name,
            "Phone": phone,
            "Website": website,
            "Email": email,
            "Address": address,
            "Category": category,
        })

    df = pd.DataFrame(results)
    return df
