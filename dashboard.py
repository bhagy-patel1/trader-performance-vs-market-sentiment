import os
from pathlib import Path

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

st.set_page_config(
    page_title="Trader Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

@st.cache_data
def load_data():
    trades = pd.read_csv(DATA_DIR / "historical_data.csv")
    sentiment = pd.read_csv(DATA_DIR / "fear_greed_index.csv")

    trades["date"] = pd.to_datetime(
        trades["Timestamp IST"],
        format="%d-%m-%Y %H:%M",
        errors="coerce"
    )
    sentiment["date"] = pd.to_datetime(
        sentiment["date"],
        errors="coerce"
    )

    trades["date_only"] = trades["date"].dt.date
    sentiment["date_only"] = sentiment["date"].dt.date

    merged = trades.merge(
        sentiment[["date_only", "classification", "value"]],
        on="date_only",
        how="left"
    )

    merged["win"] = (merged["Closed PnL"] > 0).astype(int)
    merged["abs_pnl"] = merged["Closed PnL"].abs()
    merged["pnl_per_usd"] = merged["Closed PnL"] / np.where(
        merged["Size USD"] == 0,
        np.nan,
        merged["Size USD"]
    )

    return merged


def build_filters(df):
    st.sidebar.header("Filters")

    sentiment_options = sorted(df["classification"].dropna().unique())
    sentiment_filter = st.sidebar.multiselect(
        "Market Sentiment",
        options=sentiment_options,
        default=sentiment_options
    )

    min_date = df["date_only"].min()
    max_date = df["date_only"].max()
    date_range = st.sidebar.date_input(
        "Date range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    if len(date_range) != 2:
        start_date, end_date = min_date, max_date
    else:
        start_date, end_date = date_range

    direction_options = sorted(df["Direction"].dropna().unique())
    direction_filter = st.sidebar.multiselect(
        "Trade Direction",
        options=direction_options,
        default=direction_options
    )

    filtered = df[
        df["classification"].isin(sentiment_filter) &
        df["Direction"].isin(direction_filter) &
        (df["date_only"] >= start_date) &
        (df["date_only"] <= end_date)
    ]

    return filtered, start_date, end_date


def plot_bar(series, title, ylabel):
    fig, ax = plt.subplots(figsize=(8, 4))
    series.plot(kind="bar", ax=ax, color=sns.color_palette("tab10"))
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.set_xlabel("")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    return fig


merged = load_data()

st.title("📊 Trader Performance Dashboard")
st.markdown(
    "Explore trade performance, win rate, and sentiment signals for Hyperliquid traders. Use the sidebar filters to refine the dataset."
)

if merged.empty:
    st.error("No data was loaded. Verify the CSV files exist in the data folder.")
    st.stop()

filtered, start_date, end_date = build_filters(merged)

st.markdown(
    f"**Showing {len(filtered):,} trades from {start_date} to {end_date}.**"
)

if filtered.empty:
    st.warning("No trades match the selected filters. Adjust the sentiment, direction, or date range.")
    st.stop()

col1, col2, col3, col4, col5, col6 = st.columns(6)
col1.metric("Total Trades", f"{len(filtered):,}")
col2.metric("Total PnL", f"${filtered['Closed PnL'].sum():,.0f}")
col3.metric("Win Rate", f"{filtered['win'].mean() * 100:.2f}%")
col4.metric("Unique Traders", f"{filtered['Account'].nunique():,}")
col5.metric("Average Trade Size", f"${filtered['Size USD'].mean():,.0f}")
col6.metric("Average PnL/Trade", f"${filtered['Closed PnL'].mean():,.2f}")

summary = filtered.groupby("classification").agg(
    Trades=("Closed PnL", "count"),
    Avg_PnL=("Closed PnL", "mean"),
    Win_Rate=("win", "mean"),
    Avg_Size=("Size USD", "mean")
).reset_index()
summary["Win_Rate"] = summary["Win_Rate"] * 100
summary = summary.round({"Avg_PnL": 2, "Win_Rate": 2, "Avg_Size": 0})

st.subheader("Sentiment Performance Summary")
st.dataframe(summary, use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    fig = plot_bar(summary.set_index("classification")["Avg_PnL"], "Average PnL by Sentiment", "Average PnL")
    st.pyplot(fig)
with col2:
    fig = plot_bar(summary.set_index("classification")["Win_Rate"], "Win Rate by Sentiment", "Win Rate (%)")
    st.pyplot(fig)

col1, col2 = st.columns(2)
with col1:
    fig = plot_bar(summary.set_index("classification")["Trades"], "Trade Count by Sentiment", "Trades")
    st.pyplot(fig)
with col2:
    fig = plot_bar(summary.set_index("classification")["Avg_Size"], "Average Position Size by Sentiment", "USD")
    st.pyplot(fig)

st.subheader("Trade Direction Mix")
direction_counts = (
    filtered.groupby(["classification", "Direction"]).size()
    .unstack(fill_value=0)
)

if not direction_counts.empty:
    fig, ax = plt.subplots(figsize=(10, 5))
    direction_counts.plot(kind="bar", stacked=True, ax=ax, color=sns.color_palette("muted"))
    ax.set_title("Long vs Short Trades by Sentiment")
    ax.set_ylabel("Trade Count")
    ax.set_xlabel("Market Sentiment")
    ax.legend(title="Direction", bbox_to_anchor=(1.02, 1), loc="upper left")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    st.pyplot(fig)

st.subheader("Top and Bottom Traders")
left, right = st.columns(2)
with left:
    top_traders = (
        filtered.groupby("Account")["Closed PnL"].sum()
        .sort_values(ascending=False)
        .head(10)
    )
    st.write("Top 10 Traders by Total PnL")
    st.bar_chart(top_traders)
with right:
    bottom_traders = (
        filtered.groupby("Account")["Closed PnL"].sum()
        .sort_values(ascending=True)
        .head(10)
    )
    st.write("Bottom 10 Traders by Total PnL")
    st.bar_chart(bottom_traders)

with st.expander("View Raw Trade Data"):
    st.dataframe(filtered.reset_index(drop=True).head(200), use_container_width=True)


