# fetch_news.py

from newsapi import NewsApiClient
import json
import os
from datetime import date

# Step 1: Initialize the API client
api_key = "d65e158e452e4a0b8a1ae67a6493527d"  # replace this line with your key
newsapi = NewsApiClient(api_key=api_key)

# Step 2: Define your query
query = "economy OR finance OR stock market"
language = "en"

# Step 3: Fetch the latest articles
response = newsapi.get_everything(
    q=query,
    language=language,
    sort_by='publishedAt',
    page_size=100  # fetch up to 100 recent articles
)

# Step 4: Extract article list
articles = response.get("articles", [])
print(f"Fetched {len(articles)} articles")

# Step 5: Save results as a JSON file
os.makedirs("data/raw", exist_ok=True)
filename = f"data/raw/news_{date.today()}.json"

with open(filename, "w", encoding="utf-8") as f:
    json.dump(articles, f, ensure_ascii=False, indent=4)

print(f"✅ Saved data to {filename}")
