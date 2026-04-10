def analyze_feedback(file_path):
    positive_words = ["good", "great", "smooth", "nice", "loved", "happy"]
    negative_words = ["crash", "slow", "bug", "failed", "lag", "issue", "terrible", "not working"]

    pos = 0
    neg = 0

    with open(file_path, "r") as f:
        lines = f.readlines()

    for line in lines:
        text = line.lower()
        if any(word in text for word in positive_words):
            pos += 1
        if any(word in text for word in negative_words):
            neg += 1

    return {
        "positive": pos,
        "negative": neg,
        "total": len(lines)
    }