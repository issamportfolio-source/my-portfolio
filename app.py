import os

from flask import Flask, redirect, render_template, send_from_directory, url_for

from videos import FEATURED, VIDEOS

app = Flask(__name__)

DRIVE_FOLDERS = {
    "UGC": "https://drive.google.com/drive/folders/1UzFcjVJxCZD5rqodsqVO4XXJaXB08r1K?usp=drive_link",
    "EVENT": "https://drive.google.com/drive/folders/1iUInM-rfpKv5JVvyHcaaBMvZyvGH9nZ2?usp=drive_link",
    "RESTAURANT": "https://drive.google.com/drive/folders/1UIrkGYJWQKpiZWPgFcoaYbu5w5TtBKf4?usp=drive_link",
    "TECH": "https://drive.google.com/drive/folders/1flMQU7ZHOmWHazXszRyQs8y2vN06wUoe?usp=drive_link",
}

CATEGORIES = list(DRIVE_FOLDERS)

VIDEOS_BY_ID = {video["id"]: video for video in VIDEOS}
FEATURED_VIDEOS = [VIDEOS_BY_ID[video_id] for video_id in FEATURED]


@app.route("/")
def home():
    return render_template("index.html", videos=FEATURED_VIDEOS[:4])


@app.route("/work")
def work():
    return render_template(
        "work.html",
        categories=CATEGORIES,
        videos=FEATURED_VIDEOS
    )


@app.route("/work/<category>")
def work_category(category):
    category = category.upper()

    # Old name of the TECH category: keep shared links working
    if category == "TIC":
        return redirect(url_for("work_category", category="TECH"))

    if category not in DRIVE_FOLDERS:
        return redirect(url_for("work"))

    return render_template(
        "work.html",
        categories=CATEGORIES,
        selected_category=category,
        videos=[v for v in VIDEOS if v["category"] == category],
        drive_link=DRIVE_FOLDERS[category]
    )


# On Vercel, files in public/ are served by the CDN before reaching this route.
# It is only used when running the site locally.
@app.route("/videos/<path:filename>")
def video_file(filename):
    return send_from_directory(os.path.join(app.root_path, "public", "videos"), filename)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port)
