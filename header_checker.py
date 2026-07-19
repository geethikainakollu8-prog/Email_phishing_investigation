def analyze_headers(email):

    result = {
        "Reply-To": email.get("Reply-To", "Not Found"),
        "Return-Path": email.get("Return-Path", "Not Found"),
        "Message-ID": email.get("Message-ID", "Not Found"),
        "SPF": "Not Found",
        "DKIM": "Not Found",
        "DMARC": "Not Found"
    }

    if "Received-SPF" in email:
        result["SPF"] = email["Received-SPF"]

    if "DKIM-Signature" in email:
        result["DKIM"] = "Present"

    if "Authentication-Results" in email:
        auth = email["Authentication-Results"].lower()

        if "dmarc=pass" in auth:
            result["DMARC"] = "PASS"

        elif "dmarc=fail" in auth:
            result["DMARC"] = "FAIL"

    return result