import os
from flask import Flask, render_template

app = Flask(__name__)


CATEGORIES = [
    "UGC",
    "EVENT",
    "RESTAURANT",
    "TIC"
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/work")
def work():
    return render_template(
        "work.html",
        categories=CATEGORIES
    )


@app.route("/work/<category>")
def work_category(category):

    category = category.upper()

    if category not in CATEGORIES:
        return render_template(
            "work.html",
            categories=CATEGORIES
        )

    return render_template(
        "work.html",
        categories=CATEGORIES,
        selected_category=category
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
    