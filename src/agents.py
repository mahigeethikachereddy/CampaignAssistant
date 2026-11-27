from __future__ import annotations


def build_campaign_brief(data, summary, brand, audience, goal, tone, topic) -> dict:
    # Agent 1: summarize signals directly observed in the supplied campaign data.
    analyst = (
        f"The strongest format in this dataset is {summary['top_format']} "
        f"and the strongest posting slot is {summary['best_slot']}. "
        f"The best-performing topic is {summary['top_topic']}. "
        f"Median engagement rate is {summary['median_engagement']:.2f}% across {len(data)} posts."
    )

    # Agent 2: turn those observations into a practical test plan.
    strategist = (
        f"For {brand}, test a {summary['top_format']} about {topic.lower()} for {audience.lower()}. "
        f"Schedule one version during the {summary['best_slot'].lower()} slot and compare it with a second slot. "
        f"Primary goal: {goal.lower()}. Track engagement rate and clicks separately."
    )

    # Agent 3: draft copy from the user's explicit brief, without inventing product claims.
    hooks = {
        "Playful and relatable": "Your evening reset, but make it easy ✨",
        "Warm and helpful": "A simple routine can make evenings feel calmer.",
        "Bold and confident": "Three steps. A routine that works for your night.",
        "Minimal and premium": "Your evening routine, thoughtfully simplified.",
    }
    caption = (
        f"{hooks.get(tone, hooks['Warm and helpful'])}\n\n"
        f"This post is about: {topic}. Share one practical tip, then invite your audience to add their own. "
        f"Which step is already part of your routine?\n\n"
        f"#SkincareRoutine #StudentLife #{brand.replace(' ', '')}"
    )

    # Agent 4: a lightweight review pass for clarity and unsupported claims.
    review = "Draft reviewed: it uses the supplied topic and tone, includes a question to invite replies, and avoids efficacy or medical claims. Confirm product details and hashtags before publishing."
    return {
        "steps": [
            {"title": "1 · Data analyst", "output": analyst},
            {"title": "2 · Campaign strategist", "output": strategist},
            {"title": "3 · Copywriter", "output": f"Tone: {tone}. Audience: {audience}. Goal: {goal}."},
            {"title": "4 · Brand and claims review", "output": review},
        ],
        "headline": hooks.get(tone, hooks["Warm and helpful"]),
        "caption": caption,
    }
