#!/usr/bin/env python3
"""
linkedin_scraper.py
Simple, respectful scraper for publicly visible LinkedIn profile pages.
Usage: python linkedin_scraper.py urls.txt
Notes:
 - Only use on pages you are allowed to access.
 - This script does not log into LinkedIn or bypass protections.
"""

import sys
import time
import random
import csv
import re
import requests
from bs4 import BeautifulSoup
import json

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) " \
                  "AppleWebKit/537.36 (KHTML, like Gecko) " \
                  "Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}

TIMEOUT = 15
MAX_RETRIES = 2

def safe_get(url):
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
            resp.raise_for_status()
            return resp.text
        except Exception as e:
            print(f"[warn] GET failed (attempt {attempt}) for {url}: {e}")
            time.sleep(1 + attempt * 1.5)
    return None

def parse_profile(html, url):
    soup = BeautifulSoup(html, "html.parser")
    name = headline = summary = followers = address = email = posts = None

    # 1) Title tag
    title_tag = soup.find('title')
    if title_tag:
        name = title_tag.get_text(strip=True).split("|")[0].strip()

    # 2) Headline from h2
    h2_tag = soup.find('h2')
    if h2_tag:
        headline = h2_tag.get_text(strip=True)

    # 3) Followers and description from og:description
    og_desc = soup.find('meta', {"property": "og:description"})
    if og_desc and og_desc.get("content"):
        content = og_desc.get("content")
        followers_match = re.search(r'\b(\d[\d,.]*)\s+followers\b', content)
        if followers_match:
            followers = followers_match.group(1)
        if "|" in content:
            summary = content.split("|", 1)[1].strip()
        else:
            summary = content

    # 4) Description from paragraph
    desc_tag = soup.find('p', class_='break-words')
    if desc_tag and not summary:
        summary = desc_tag.get_text(strip=True)

    # 5) Extract posts count
    posts_match = re.search(r'(\d[\d,]*)\s+posts?', html, re.IGNORECASE)
    if posts_match:
        posts = posts_match.group(1)

    # 6) Extract email
    email_match = re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', html)
    if email_match:
        email = email_match.group(0)

    # 7) Extract address from text or structured data
    text = soup.get_text()
    address_match = re.search(r'\d+\s+[A-Za-z\s]+(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Drive|Dr|Lane|Ln|Way|Court|Ct)[,\s]+[A-Za-z\s]+[,\s]+[A-Z]{2}\s+\d{5}', text)
    if address_match:
        address = ' '.join(address_match.group(0).split())

    return {
        "url": url,
        "name": name or "null",
        "headline": headline or "null",
        "followers": followers or "null",
        "posts": posts or "null",
        "address": address or "null",
        "email": email or "null",
        "summary": summary or "null"
    }

def main(urls_file):
    with open(urls_file, "r", encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip()]

    results = []
    for i, url in enumerate(urls, start=1):
        print(f"[{i}/{len(urls)}] Fetching: {url}")
        html = safe_get(url)
        if not html:
            print(f"[error] Could not fetch {url}")
            results.append({"url": url, "name":"null", "headline":"null", "followers":"null", "posts":"null", "address":"null", "email":"null", "summary":"null"})
            continue

        data = parse_profile(html, url)
        results.append(data)
        print(f"  ✓ {data['name']}")

        # polite random sleep
        if i < len(urls):
            delay = random.uniform(3.0, 7.5)
            print(f"  sleeping {delay:.1f}s")
            time.sleep(delay)

    # Write CSV
    csv_out = "profiles.csv"
    with open(csv_out, "w", newline="", encoding="utf-8") as csvfile:
        fieldnames = ["url","name","headline","followers","posts","address","email","summary"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for r in results:
            writer.writerow(r)

    # Write JSON
    json_out = "profiles.json"
    with open(json_out, "w", encoding="utf-8") as jsonfile:
        json.dump(results, jsonfile, indent=2, ensure_ascii=False)

    print(f"\nDone. {len(results)} profiles written to:")
    print(f"  - {csv_out}")
    print(f"  - {json_out}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python linkedin_scraper.py urls.txt")
        sys.exit(1)
    main(sys.argv[1])
