def is_valid_score(score):
    return score >= 0 and score <= 100

def classify_score(score):
    if score >= 85:
        return "Excellent"
    elif score >= 50:
        return "Passed"
    else:
        return "Failed"

def get_advice(score):
    if score < 0 or score > 100:
        return "Invalid score"
    elif score >= 85:
        return "try advanced exercises."
    elif score >= 70:
        return "review small mistakes and practice more."
    elif score >= 50:
        return "passed but need more practice."
    else:
        return "should review the basics"