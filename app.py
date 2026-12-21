import os
from flask import Flask, render_template, redirect

app = Flask(__name__)

CATEGORIES = [
    "UGC",
    "EVENT",
    "RESTAURANT",
    "TIC"
]

DRIVE_FOLDERS = {
    "UGC": "https://drive.google.com/drive/folders/1UzFcjVJxCZD5rqodsqVO4XXJaXB08r1K?usp=drive_link",
    "EVENT": "https://drive.google.com/drive/folders/1iUInM-rfpKv5JVvyHcaaBMvZyvGH9nZ2?usp=drive_link",
    "RESTAURANT": "https://drive.google.com/drive/folders/1UIrkGYJWQKpiZWPgFcoaYbu5w5TtBKf4?usp=drive_link",
    "TIC": "https://drive.google.com/drive/folders/1flMQU7ZHOmWHazXszRyQs8y2vN06wUoe?usp=drive_link"
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/work")
def work():
    return render_template("work.html", categories=CATEGORIES)


@app.route("/work/<category>")
def work_category(category):
    category = category.upper()

    if category not in CATEGORIES:
        return redirect("/work")

    return render_template(
        "work.html",
        categories=CATEGORIES,
        selected_category=category,
        drive_link=DRIVE_FOLDERS[category]
    )


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port)
