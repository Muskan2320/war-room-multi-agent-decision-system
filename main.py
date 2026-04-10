import json
from tools.metrics_tool import analyze_metrics
from tools.sentiment_tool import analyze_feedback
from agents.pm_agent import pm_agent
from agents.data_agent import data_agent
from agents.marketing_agent import marketing_agent
from agents.risk_agent import risk_agent
from agents.decision_agent import decision_agent

logs = []

with open("data/release_notes.txt", "r") as f:
    release_notes = f.read()

metrics_summary = analyze_metrics("data/metrics.json")
feedback_summary = analyze_feedback("data/feedback.txt")

print("Metrics:", metrics_summary)
print("Feedback:", feedback_summary)

logs.append({"step": "metrics_analysis", "output": metrics_summary})
logs.append({"step": "feedback_analysis", "output": feedback_summary})

pm_output = pm_agent(metrics_summary, feedback_summary, release_notes)
print("PM Done")
logs.append({
    "step": "pm_agent",
    "input": {"metrics": metrics_summary, "feedback": feedback_summary},
    "output": pm_output
})

data_output = data_agent(metrics_summary)
print("Data Done")
logs.append({
    "step": "data_agent",
    "input": {"metrics": metrics_summary},
    "output": data_output
})

marketing_output = marketing_agent(feedback_summary)
print("Marketing Done")
logs.append({
    "step": "marketing_agent",
    "input": {"feedback": feedback_summary},
    "output": marketing_output
})

risk_output = risk_agent(pm_output, data_output, marketing_output)
print("Risk Done")
logs.append({
    "step": "risk_agent",
    "input": {
        "pm": pm_output,
        "data": data_output,
        "marketing": marketing_output
    },
    "output": risk_output
})

decision_output = decision_agent(pm_output, data_output, marketing_output, risk_output)
decision = decision_output.get("decision", "Pause")

logs.append({
    "step": "decision_agent",
    "input": {
        "pm": pm_output,
        "data": data_output,
        "marketing": marketing_output,
        "risk": risk_output
    },
    "output": decision_output
})

risk_score = (
    metrics_summary["crash_increase"] * 10 +
    metrics_summary["latency_increase"] / 100 +
    metrics_summary["conversion_drop"] * 10 +
    (feedback_summary["negative"] / feedback_summary["total"])
)

confidence = round(1 - risk_score, 2)
confidence = max(0.2, min(confidence, 0.9))

confidence_level = "Low" if confidence < 0.4 else "Medium" if confidence < 0.7 else "High"

action_plan = [
    "Pause rollout immediately",
    "Fix Android crash issues",
    "Reduce API latency to acceptable threshold (<250ms)",
    "Stabilize payment gateway failures",
    "Monitor recovery metrics for 24–48 hours"
]

action_plan_structured = [
    {"action": a, "owner": "Engineering Team"} for a in action_plan
]

communication_plan = {
    "internal": "Share metrics degradation, risks and action plan with stakeholders",
    "external": "Acknowledge ongoing issues, provide ETA for fixes, and reassure users of active resolution"
}

final_output = {
    "decision": decision,
    "rationale": {
        "key_drivers": [
            f"DAU dropped by {metrics_summary['dau_drop']}",
            f"Crash rate increased by {round(metrics_summary['crash_increase'], 3)}",
            f"Latency increased by {metrics_summary['latency_increase']} ms",
            f"Conversion dropped by {round(metrics_summary['conversion_drop'], 3)}",
            f"Negative feedback higher than positive ({feedback_summary['negative']} vs {feedback_summary['positive']})"
        ],
        "summary": "Declining engagement, rising failures and negative sentiment indicate degraded user experience and justify pausing rollout to prevent further impact",
        "agent_insights": {
            "pm": pm_output,
            "data": data_output,
            "marketing": marketing_output,
            "decision": decision_output
        }
    },
    "risk_register": {
        "risks": sorted(set(r.strip().capitalize() for r in risk_output.get("risks", []))),
        "mitigation": risk_output.get("mitigation", []),
        "gaps": risk_output.get("gaps", [])
    },
    "action_plan_24_48h": action_plan_structured,
    "communication_plan": communication_plan,
    "confidence_score": {
        "score": confidence,
        "level": confidence_level,
        "reason": "Based on severity of metric degradation and negative feedback",
        "improve_by": [
            "Collect more user feedback",
            "Run controlled A/B rollout",
            "Stabilize crash and latency issues"
        ]
    }
}

with open("output/decision.json", "w") as f:
    json.dump(final_output, f, indent=2)

with open("output/trace_logs.json", "w") as f:
    json.dump(logs, f, indent=2)

print("Final decision:", decision)
print("Confidence:", confidence, "-", confidence_level)
print("Saved to output/decision.json")
print("Trace logs saved to output/trace_logs.json")