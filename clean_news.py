# clean_news.py

import pandas as pd
import json
import os
import re
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import nltk

# Download NLTK resources (first time only)
nltk.download('punkt')
nltk.download('stopwords')

# Step 1: Load the latest JSON file from data/raw
raw_path = "data/raw"
files = [f for f in os.listdir(raw_path) if f.endswith(".json")]
if not files:
    raise FileNotFoundError("No raw data file found in data/raw folder.")
latest_file = sorted(files)[-1]
file_path = os.path.join(raw_path, latest_file)

print(f"🔹 Cleaning file: {latest_file}")

with open(file_path, "r", encoding="utf-8") as f:
    data = json.load(f)

# Step 2: Convert to DataFrame
df = pd.DataFrame(data)
print(f"✅ Loaded {len(df)} articles")

# Step 3: Keep only important columns
df = df[['source', 'title', 'description', 'content', 'publishedAt']]
df['source'] = df['source'].apply(lambda x: x.get('name') if isinstance(x, dict) else x)

# Step 4: Combine text fields
df['full_text'] = df[['title', 'description', 'content']].astype(str).agg(' '.join, axis=1)

# Step 5: Clean the text
stop_words = set(stopwords.words('english'))

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'http\S+', '', text)  # remove URLs
    text = re.sub(r'[^a-z\s]', '', text)  # keep only letters
    words = word_tokenize(text)
    words = [w for w in words if w not in stop_words and len(w) > 2]
    return ' '.join(words)

df['clean_content'] = df['full_text'].apply(clean_text)

# Step 6: Save cleaned data
os.makedirs("data/processed", exist_ok=True)
cleaned_path = f"data/processed/cleaned_{latest_file.replace('.json', '.csv')}"

df.to_csv(cleaned_path, index=False, encoding='utf-8')
print(f"✅ Cleaned file saved to {cleaned_path}")
