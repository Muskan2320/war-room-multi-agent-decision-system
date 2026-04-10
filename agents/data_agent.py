from llm import call_llm
import json

def data_agent(metrics_summary):
    prompt = f"""
You are a Data Analyst.

Metrics: {metrics_summary}

Return ONLY JSON:

{{
  "trends": "...",
  "anomalies": ["..."],
  "risk_level": "low/medium/high"
}}
"""
    return json.loads(call_llm(prompt))