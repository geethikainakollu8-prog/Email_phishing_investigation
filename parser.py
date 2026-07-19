from email import policy
from email.parser import BytesParser


def parse_email(filepath):

    with open(filepath, "rb") as file:

        email = BytesParser(
            policy=policy.default
        ).parse(file)


    body = ""


    if email.is_multipart():

        for part in email.walk():

            if part.get_content_type()=="text/plain":

                body += part.get_content()

    else:

        body = email.get_content()


    return body