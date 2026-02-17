def calculate_weighted_score(criteria, scores):
    total = 0
    for c in criteria:
        name = c["name"]
        weight = c["weight"]
        total += scores.get(name, 5) * weight
    return round(total, 2)

def determine_confidence(top_score, second_score):
    diff = abs(top_score - second_score)
    if diff > 1.5:
        return "High"
    elif diff > 0.75:
        return "Medium"
    else:
        return "Low"
