import json

def analyze_metrics(file_path):
    with open(file_path, "r") as f:
        data = json.load(f)

    dau = [d["dau"] for d in data.values()]
    crash = [d["crash_rate"] for d in data.values()]
    latency = [d["latency"] for d in data.values()]
    conversion = [d["conversion"] for d in data.values()]
    tickets = [d["tickets"] for d in data.values()]

    return {
        "dau_drop": dau[0] - dau[-1],
        "crash_increase": crash[-1] - crash[0],
        "latency_increase": latency[-1] - latency[0],
        "conversion_drop": conversion[0] - conversion[-1],
        "ticket_increase": tickets[-1] - tickets[0]
    }