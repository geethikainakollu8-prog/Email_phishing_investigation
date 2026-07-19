import os


def generate_report(result):

    if not os.path.exists("reports"):
        os.makedirs("reports")


    with open(
        "reports/report.txt",
        "w"
    ) as file:


        file.write(
            "PHISHING INVESTIGATION REPORT\n\n"
        )


        file.write(
            f"Status : {result['status']}\n"
        )


        file.write(
            f"Risk Score : {result['risk_score']}%\n\n"
        )


        file.write(
            f"Keywords Found : {result['keywords']}\n"
        )


        file.write(
            f"Suspicious URLs : {result['urls']}\n"
        )