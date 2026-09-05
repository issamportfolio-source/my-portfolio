import os
from flask import Flask, render_template
from urllib.parse import quote

app = Flask(__name__)


def get_videos():
    videos_folder = os.path.join("static", "videos")
    videos = []

    if os.path.exists(videos_folder):
        all_files = os.listdir(videos_folder)

        raw_videos = sorted([
            v for v in all_files
            if v.lower().endswith((".mp4", ".mov", ".webm", ".m4v"))
        ])

        for v in raw_videos:
            videos.append({
                "filename": v,
                "url_encoded": quote(v)
            })

    return videos


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/work")
def work():
    videos = get_videos()
    return render_template("work.html", videos=videos)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
   app.run(debug=True, port=8000)