def calculate_credit_score(data):
    """
    Simple scoring logic:
    - More transactions = higher score
    - Higher total value = higher score
    - Long account age = higher score
    """
    score = 0
    score += min(data["transaction_count"] / 10, 40)
    score += min(data["total_value"] / 1000, 30)
    score += min(data["account_age_years"] * 2, 20)

    if data["is_staking"]:
        score += 10

    return round(score, 2)
