# Campaign Assistant

A Streamlit portfolio prototype that turns campaign performance data into an exploratory dashboard and a transparent, multi-step campaign brief.

## Features

- Upload and clean campaign CSV data, with checks for missing columns, invalid metrics, and zero impressions.
- Explore engagement by format, topic, and posting time.
- Generate a sample brief through four visible roles: data analyst, campaign strategist, copywriter, and brand/claims reviewer.
- Start with fictional sample campaign data or use your own records.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## CSV columns

Required columns: `platform`, `format`, `topic`, `post_time`, `impressions`, `likes`, `comments`, `shares`, `clicks`.

Example:

```csv
platform,format,topic,post_time,impressions,likes,comments,shares,clicks
Instagram,Reel,skincare,Evening,12000,960,85,112,340
```

Engagement rate is calculated as `(likes + comments + shares) / impressions * 100`. Clicks are shown separately and are not included in engagement rate.

## About the workflow

This prototype calls four small specialist functions in sequence. It is a transparent agent-style workflow, not an autonomous external-service integration. The campaign brief is generated from the selected audience, goal, topic, tone, and observed dataset summaries. No external LLM API key is required.

The included records are fictional demo data. The app reports descriptive patterns in the uploaded data; those patterns do not establish causation or guarantee future performance. Review generated copy and verify product claims before publishing.

## Suggested project walkthrough

1. Open the dashboard and explain the CSV cleaning and engagement-rate calculation.
2. Point out that the charts summarize the uploaded data rather than claim universal best practices.
3. Generate a campaign brief and walk through each role's output.
4. Upload a different CSV and show how the analysis changes.
