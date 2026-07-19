def get_risk_level(score):

    if score >= 75:
        return "HIGH"

    elif score >= 40:
        return "MEDIUM"

    else:
        return "LOW"



def calculate_risk(keywords, urls):

    score = 0

    score += len(keywords) * 10

    score += len(urls) * 30


    if score > 100:
        score = 100


    return score