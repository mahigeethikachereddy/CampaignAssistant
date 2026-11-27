from __future__ import annotations

import pandas as pd


REQUIRED_COLUMNS = ["platform", "format", "topic", "post_time", "impressions", "likes", "comments", "shares", "clicks"]


def prepare_campaign_data(frame: pd.DataFrame) -> pd.DataFrame:
    missing = sorted(set(REQUIRED_COLUMNS) - set(frame.columns))
    if missing:
        raise ValueError("Missing required CSV column(s): " + ", ".join(missing))
    data = frame[REQUIRED_COLUMNS].copy()
    for col in ["platform", "format", "topic", "post_time"]:
        data[col] = data[col].fillna("Unknown").astype(str).str.strip()
    for col in ["impressions", "likes", "comments", "shares", "clicks"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")
    data = data.dropna(subset=["impressions", "likes", "comments", "shares", "clicks"])
    data = data.drop_duplicates().copy()
    if data.empty:
        raise ValueError("No usable rows found. Check that the metric columns contain numbers.")
    if (data["impressions"] <= 0).any():
        raise ValueError("Impressions must be greater than zero for every row.")
    if (data[["likes", "comments", "shares", "clicks"]] < 0).any().any():
        raise ValueError("Likes, comments, shares, and clicks cannot be negative.")
    data["engagements"] = data["likes"] + data["comments"] + data["shares"]
    data["engagement_rate"] = data["engagements"] / data["impressions"] * 100
    return data.reset_index(drop=True)


def analyze_campaigns(data: pd.DataFrame) -> dict:
    format_performance = data.groupby("format", as_index=False)["engagement_rate"].mean().sort_values("engagement_rate", ascending=False)
    topic_performance = data.groupby("topic", as_index=False)["engagement_rate"].mean().sort_values("engagement_rate", ascending=False)
    slot_performance = data.groupby("post_time")["engagement_rate"].mean().sort_values(ascending=False)
    return {
        "median_engagement": float(data["engagement_rate"].median()),
        "top_format": str(format_performance.iloc[0]["format"]),
        "best_slot": str(slot_performance.index[0]),
        "format_performance": format_performance,
        "topic_performance": topic_performance,
        "slot_performance": slot_performance,
        "top_topic": str(topic_performance.iloc[0]["topic"]),
    }
