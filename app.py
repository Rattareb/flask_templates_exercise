from flask import Flask, render_template, request
from flask_bootstrap import Bootstrap5
from datetime import datetime

app = Flask(__name__)
bootstrap = Bootstrap5(app)

def current_year():
    return datetime.now().year

@app.route("/")
def home():
    return render_template("home.html", page_title="Home", year=current_year())

@app.route("/about")
def about():
    return render_template("about.html", page_title="About", year=current_year())

@app.route("/contact", methods=["GET", "POST"])
def contact():
    submitted = False
    name = ""
    email = ""

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        submitted = True

    return render_template(
        "contact.html",
        page_title="Contact",
        year=current_year(),
        submitted=submitted,
        name=name,
        email=email
    )

if __name__ == "__main__":
    app.run(debug=True)
