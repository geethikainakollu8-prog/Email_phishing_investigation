def check_keywords(text):

    keywords=[
        "urgent",
        "verify",
        "password",
        "account blocked",
        "click here",
        "login",
        "bank",
        "suspended"
    ]


    found=[]


    text=text.lower()


    for word in keywords:

        if word in text:
            found.append(word)



    return found