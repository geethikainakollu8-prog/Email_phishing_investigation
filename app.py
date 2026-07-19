from flask import Flask, render_template, request
import os

from modules.analyzer import analyze_email

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    # Must match the input name in index.html
    file = request.files["email"]

    if file.filename == "":
        return "No file selected."

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    result = analyze_email(filepath)

    return render_template(
        "report.html",
        result=result
    )


if __name__ == "__main__":
    app.run(debug=True)