# sentiment_analysis.py

import pandas as pd
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk
import os

# Download VADER model (first time only)
nltk.download('vader_lexicon')

# Step 1: Load your cleaned data
data_path = "data/processed"
files = [f for f in os.listdir(data_path) if f.endswith(".csv")]
if not files:
    raise FileNotFoundError("No cleaned CSV found in data/processed folder.")
latest_file = sorted(files)[-1]
file_path = os.path.join(data_path, latest_file)

print(f"🔹 Analyzing file: {latest_file}")
df = pd.read_csv(file_path)

# Step 2: Initialize VADER
sia = SentimentIntensityAnalyzer()

# Step 3: Compute sentiment scores
df['sentiment_score'] = df['clean_content'].astype(str).apply(lambda x: sia.polarity_scores(x)['compound'])

# Step 4: Classify overall sentiment
def label_sentiment(score):
    if score > 0.05:
        return 'Positive'
    elif score < -0.05:
        return 'Negative'
    else:
        return 'Neutral'

df['sentiment_label'] = df['sentiment_score'].apply(label_sentiment)

# Step 5: Save results
os.makedirs("data/sentiment", exist_ok=True)
output_path = f"data/sentiment/sentiment_{latest_file}"
df.to_csv(output_path, index=False, encoding='utf-8')

print(f"✅ Sentiment analysis complete! File saved to {output_path}")
print(df[['title', 'sentiment_label', 'sentiment_score']].head(10))
