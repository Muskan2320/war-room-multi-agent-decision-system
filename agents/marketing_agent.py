from llm import call_llm
import json

def marketing_agent(feedback_summary):
    prompt = f"""
You are a Marketing Analyst.

Feedback: {feedback_summary}

Return ONLY JSON:

{{
  "sentiment": "positive/neutral/negative",
  "issues": ["..."],
  "advice": "..."
}}
"""
    return json.loads(call_llm(prompt))