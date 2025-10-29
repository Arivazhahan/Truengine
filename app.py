# app.py — Optimized and production-ready Senticonomy Dashboard

import os
import pandas as pd
import streamlit as st
import plotly.express as px

# ---------------------------------
# ✅ Streamlit Page Setup
# ---------------------------------
st.set_page_config(
    page_title="Senticonomy Dashboard",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("📰 Senticonomy — News Sentiment Analysis Dashboard")
st.caption("Visualizing sentiment trends from global news data")
st.markdown("---")

# ---------------------------------
# 🧩 Helper Function to Load Data
# ---------------------------------
@st.cache_data(show_spinner=False)
def load_latest_sentiment():
    """Load the most recent sentiment CSV file."""
    data_path = "data/sentiment"
    files = [f for f in os.listdir(data_path) if f.endswith(".csv")]
    if not files:
        st.error("❌ No sentiment files found! Run sentiment_analysis.py first.")
        return None

    latest_file = sorted(files)[-1]
    df = pd.read_csv(os.path.join(data_path, latest_file))

    # Ensure date parsing and remove timezone awareness
    if 'publishedAt' in df.columns:
        df['publishedAt'] = pd.to_datetime(df['publishedAt'], errors='coerce')
        df['publishedAt'] = df['publishedAt'].dt.tz_localize(None)

    return df, latest_file

# ---------------------------------
# 📥 Load Data
# ---------------------------------
data = load_latest_sentiment()
if data is None:
    st.stop()

df, latest_file = data
st.caption(f"Loaded file: `{latest_file}` with {len(df)} records")

# ---------------------------------
# 🎛️ Sidebar Filters
# ---------------------------------
st.sidebar.header("🔍 Filters")

# Keyword Search
search_term = st.sidebar.text_input("Search Keyword (title/content)", "")

# Sentiment Filter
sentiment_types = sorted(df['sentiment_label'].dropna().unique())
sentiment_selection = st.sidebar.multiselect(
    "Sentiment Type",
    options=sentiment_types,
    default=sentiment_types
)

# Date Range Filter
if 'publishedAt' in df.columns and df['publishedAt'].notnull().any():
    min_date = df['publishedAt'].min().date()
    max_date = df['publishedAt'].max().date()
    start_date, end_date = st.sidebar.date_input(
        "Date Range", [min_date, max_date],
        min_value=min_date, max_value=max_date
    )

    # Apply date filter (safe for timezone)
    df = df[
        (df['publishedAt'].dt.date >= start_date) &
        (df['publishedAt'].dt.date <= end_date)
    ]

# Apply sentiment filter
df = df[df['sentiment_label'].isin(sentiment_selection)]

# Apply search filter
if search_term:
    mask = (
        df['clean_content'].astype(str).str.contains(search_term, case=False, na=False) |
        df['title'].astype(str).str.contains(search_term, case=False, na=False)
    )
    df = df[mask]

# Stop if no data left after filters
if df.empty:
    st.warning("⚠️ No records match your filters.")
    st.stop()

# ---------------------------------
# 📊 Sentiment Distribution
# ---------------------------------
st.subheader("📊 Sentiment Distribution")
sentiment_counts = df['sentiment_label'].value_counts().reset_index()
sentiment_counts.columns = ['Sentiment', 'Count']

fig_pie = px.pie(
    sentiment_counts,
    names='Sentiment',
    values='Count',
    color='Sentiment',
    color_discrete_map={
        'Positive': '#00CC96',
        'Negative': '#EF553B',
        'Neutral': '#636EFA'
    },
    hole=0.4,
    title="Sentiment Breakdown"
)
st.plotly_chart(fig_pie, use_container_width=True)

# ---------------------------------
# ⏱️ Sentiment Over Time
# ---------------------------------
if 'publishedAt' in df.columns and df['publishedAt'].notnull().any():
    st.subheader("📈 Sentiment Trend Over Time")
    daily_sentiment = (
        df.groupby(df['publishedAt'].dt.date)['sentiment_score']
        .mean()
        .reset_index()
        .rename(columns={'publishedAt': 'Date'})
    )
    fig_line = px.line(
        daily_sentiment,
        x='Date',
        y='sentiment_score',
        markers=True,
        title="Average Sentiment Score Over Time"
    )
    st.plotly_chart(fig_line, use_container_width=True)

# ---------------------------------
# 🗞️ Top Headlines
# ---------------------------------
st.subheader("🟢 Top Positive Headlines")
for _, row in df[df['sentiment_label'] == 'Positive'].head(5).iterrows():
    st.write(f"**{row.get('title', 'No title')}**")
    st.caption(f"{row.get('source', 'Unknown Source')} — Score: {round(row.get('sentiment_score', 0), 2)}")

st.subheader("🔴 Top Negative Headlines")
for _, row in df[df['sentiment_label'] == 'Negative'].head(5).iterrows():
    st.write(f"**{row.get('title', 'No title')}**")
    st.caption(f"{row.get('source', 'Unknown Source')} — Score: {round(row.get('sentiment_score', 0), 2)}")

# ---------------------------------
# 📑 Data Table
# ---------------------------------
with st.expander("📋 View Filtered Data Table"):
    st.dataframe(df[['title', 'sentiment_label', 'sentiment_score', 'source', 'publishedAt']].head(50))