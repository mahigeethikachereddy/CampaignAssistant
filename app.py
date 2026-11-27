from __future__ import annotations

import pandas as pd
import streamlit as st

from src.agents import build_campaign_brief
from src.analytics import analyze_campaigns, prepare_campaign_data
from src.data import SAMPLE_CAMPAIGNS


st.set_page_config(page_title="Campaign Assistant", page_icon="✦", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.block-container { max-width: 1180px; padding-top: 2.3rem; }
.hero { padding: 2rem 2.2rem; border-radius: 22px; background: linear-gradient(120deg,#111827,#242c49 68%,#5147a8); color: white; margin-bottom: 1.5rem; }
.hero h1 { font-family: 'Manrope', sans-serif; font-size: 2.35rem; margin: .25rem 0 .45rem; }
.hero p { color: #d7dded; margin: 0; font-size: 1.02rem; }
.eyebrow { color: #a9b6ff; font-weight: 700; text-transform: uppercase; letter-spacing: .12em; font-size: .72rem; }
.stMetric { background: #f7f8fc; border: 1px solid #e9ebf3; border-radius: 15px; padding: 13px 16px; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<section class="hero">
  <div class="eyebrow">Campaign intelligence studio</div>
  <h1>Turn campaign data into your next idea.</h1>
  <p>Explore performance, spot patterns, and build a campaign brief with a transparent AI workflow.</p>
</section>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## Campaign Assistant")
    st.caption("A portfolio prototype using sample campaign records.")
    uploaded = st.file_uploader("Upload campaign CSV", type=["csv"])
    st.divider()
    st.markdown("### Campaign brief")
    brand = st.text_input("Brand or product", "GlowUp Skincare")
    audience = st.text_input("Target audience", "Gen Z students in India")
    goal = st.selectbox("Campaign goal", ["Increase engagement", "Drive website visits", "Build awareness", "Promote a product"])
    tone = st.selectbox("Brand voice", ["Playful and relatable", "Warm and helpful", "Bold and confident", "Minimal and premium"])
    topic = st.text_input("Campaign topic", "A simple 3-step evening skincare routine")

try:
    frame = pd.read_csv(uploaded) if uploaded else SAMPLE_CAMPAIGNS.copy()
    campaigns = prepare_campaign_data(frame)
    summary = analyze_campaigns(campaigns)
except (ValueError, pd.errors.ParserError) as error:
    st.error(str(error))
    st.info("Required CSV columns: platform, format, topic, post_time, impressions, likes, comments, shares, clicks.")
    st.stop()

if not uploaded:
    st.caption("Showing fictional sample data. Upload your own CSV to analyze it. Engagement rate is calculated as (likes + comments + shares) / impressions.")

metrics = st.columns(4)
for column, label, value, help_text in zip(
    metrics,
    ["Campaign posts", "Median engagement", "Top format", "Best posting slot"],
    [str(len(campaigns)), f"{summary['median_engagement']:.2f}%", summary["top_format"], summary["best_slot"]],
    ["Rows in the current dataset", "Median engagement rate across posts", "Highest average engagement rate", "Posting time with highest average engagement"],
):
    column.metric(label, value, help=help_text)

st.divider()
left, right = st.columns([1.2, 1])
with left:
    st.subheader("What is working")
    st.bar_chart(summary["format_performance"].set_index("format")["engagement_rate"])
    st.caption("Average engagement rate by content format")
with right:
    st.subheader("Audience response")
    st.bar_chart(summary["topic_performance"].set_index("topic")[["engagement_rate"]])
    st.caption("Average engagement rate by topic")

st.subheader("Campaign records")
show_cols = ["platform", "format", "topic", "post_time", "impressions", "engagements", "engagement_rate", "clicks"]
st.dataframe(campaigns[show_cols], use_container_width=True, hide_index=True)

st.divider()
st.subheader("Build a campaign brief")
st.write("Run a transparent four-step workflow. Each step uses the campaign data and brief details above.")
if st.button("Generate campaign brief", type="primary"):
    brief = build_campaign_brief(campaigns, summary, brand, audience, goal, tone, topic)
    for step in brief["steps"]:
        with st.expander(step["title"], expanded=True):
            st.write(step["output"])
    st.markdown("### Suggested campaign")
    st.markdown(f"**{brief['headline']}**")
    st.write(brief["caption"])
    st.caption("Draft suggestion only. Review brand claims and platform requirements before publishing.")

with st.expander("CSV format and notes"):
    st.code("platform,format,topic,post_time,impressions,likes,comments,shares,clicks\nInstagram,Reel,skincare,Evening,12000,960,85,112,340", language="csv")
    st.write("The supplied sample records are fictional and intended to demonstrate the workflow. The charts describe only the data provided; they do not establish causation or guarantee future performance.")
