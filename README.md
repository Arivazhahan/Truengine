# 📰 Senticonomy — News Sentiment Analysis & Visualization

A data engineering + NLP project that collects, cleans, and analyzes news sentiment using Python, NLTK, and Streamlit.

## 🚀 Project Workflow
1. **Data Collection** → `fetch_news.py` (NewsAPI)
2. **Cleaning & Preprocessing** → `clean_news.py`
3. **Sentiment Analysis** → `sentiment_analysis.py`
4. **Interactive Dashboard** → `app.py`

## 🧰 Tech Stack
- Python (Pandas, NLTK, Plotly, Streamlit)
- APIs: NewsAPI
- Optional AWS: S3, RDS, Lambda

## 💡 Run Locally
```bash
pip install -r requirements.txt
python -m streamlit run app.py
