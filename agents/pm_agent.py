from llm import call_llm
import json

def pm_agent(metrics_summary, feedback_summary, release_notes):
    prompt = f"""
You are a Product Manager.

Metrics: {metrics_summary}
Feedback: {feedback_summary}
Release Notes: {release_notes}

Return ONLY JSON:

{{
  "user_impact": "...",
  "key_concerns": ["..."],
  "recommendation": "Proceed/Pause/Roll Back"
}}
"""
    return json.loads(call_llm(prompt))