from pathlib import Path

import pandas as pd
import streamlit as st


DATA_FILE = Path(__file__).with_name("favorite_music_dataset.pkl")


@st.cache_data
def load_data() -> pd.DataFrame:
    if not DATA_FILE.exists():
        st.error(f"Dataset not found: {DATA_FILE.name}")
        return pd.DataFrame()

    data = pd.read_pickle(DATA_FILE)
    data["Listened_Date"] = pd.to_datetime(data["Listened_Date"], errors="coerce")
    return data


st.set_page_config(page_title="Favorite Music Dashboard", page_icon="🎵", layout="wide")

st.title("Favorite Music Dashboard")

df = load_data()

if df.empty:
    st.stop()

with st.sidebar:
    st.header("Filters")

    genres = sorted(df["Genre"].dropna().unique())
    platforms = sorted(df["Platform"].dropna().unique())

    selected_genres = st.multiselect("Genre", genres, default=genres)
    selected_platforms = st.multiselect("Platform", platforms, default=platforms)

filtered_df = df[
    df["Genre"].isin(selected_genres)
    & df["Platform"].isin(selected_platforms)
]

total_songs = len(filtered_df)
unique_artists = filtered_df["Artist"].nunique()
avg_duration = filtered_df["Duration_Minutes"].mean()

metric_1, metric_2, metric_3 = st.columns(3)
metric_1.metric("Total Listens", total_songs)
metric_2.metric("Artists", unique_artists)
metric_3.metric("Average Duration", f"{avg_duration:.2f} min" if pd.notna(avg_duration) else "0 min")

st.subheader("Music Library")
st.dataframe(filtered_df, use_container_width=True)

chart_1, chart_2 = st.columns(2)

with chart_1:
    st.subheader("Top Genres")
    genre_counts = filtered_df["Genre"].value_counts()
    st.bar_chart(genre_counts)

with chart_2:
    st.subheader("Platforms")
    platform_counts = filtered_df["Platform"].value_counts()
    st.bar_chart(platform_counts)

st.subheader("Top Songs")
top_songs = filtered_df["Song_Title"].value_counts().head(10)
st.bar_chart(top_songs)
