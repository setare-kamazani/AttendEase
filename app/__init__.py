from flask import Flask, render_template
import os

def create_app():

    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "dev-only-key-change-in-production"
    )

    @app.route("/")
    def home():
        return render_template("index.html")

    return app