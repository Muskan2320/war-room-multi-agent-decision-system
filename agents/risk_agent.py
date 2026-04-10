from llm import call_llm
import json

def risk_agent(pm_output, data_output, marketing_output):
    prompt = f"""
You are a Risk Analyst.

PM: {pm_output}
Data: {data_output}
Marketing: {marketing_output}

Return ONLY JSON:

{{
  "risks": ["..."],
  "mitigation": ["..."],
  "gaps": ["..."]
}}
"""
    return json.loads(call_llm(prompt))