from llm import call_llm
import json

def decision_agent(pm, data, marketing, risk):
    prompt = f"""
You are a final decision maker.

PM: {pm}
Data: {data}
Marketing: {marketing}
Risk: {risk}

Return ONLY JSON:
{{
  "decision": "Proceed/Pause/Roll Back",
  "reason": "..."
}}
"""
    return json.loads(call_llm(prompt))