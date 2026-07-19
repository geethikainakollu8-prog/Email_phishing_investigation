import re


def check_urls(text):

    urls=re.findall(
        r'https?://\S+',
        text
    )


    suspicious=[]


    for url in urls:

        if (
            "login" in url.lower()
            or
            "verify" in url.lower()
            or
            "secure" in url.lower()
        ):

            suspicious.append(url)



    return suspicious