from modules.keyword_checker import check_keywords
from modules.url_checker import check_urls
from modules.risk_calculator import calculate_risk
from parser import parse_email



def analyze_email(filepath):

    email_text = parse_email(filepath)


    keywords = check_keywords(email_text)

    urls = check_urls(email_text)


    score = calculate_risk(
        keywords,
        urls
    )


    result = {

        "file": filepath,

        "keywords": keywords,

        "urls": urls,

        "risk_score": score,

        "status":
        "Phishing Email"
        if score >= 50
        else
        "Safe Email"

    }


    return result