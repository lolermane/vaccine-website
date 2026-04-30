import os

from flask import Flask, redirect, render_template, url_for


app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/discovery")
def discovery():
    return render_template("discovery.html")


@app.route("/impact")
def impact():
    return render_template("impact.html")


@app.route("/jenner")
def jenner():
    return render_template("jenner.html")


@app.route("/references")
def references():
    return render_template("references.html")


# Keep the old static-page URLs working while the site is hosted by Flask.
@app.route("/<page>.html")
def legacy_page(page):
    legacy_routes = {
        "index": "home",
        "discovery": "discovery",
        "impact": "impact",
        "jenner": "jenner",
        "references": "references",
    }

    endpoint = legacy_routes.get(page)
    if endpoint is None:
        return redirect(url_for("home"))

    return redirect(url_for(endpoint))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)
