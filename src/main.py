import os

import dotenv
from flask import Flask, render_template

from homestocksystem.database import db_session, init_db

init_db()

dotenv.load_dotenv()

app = Flask(__name__)


@app.teardown_appcontext
def shutdown_session(exception=None):
    db_session.remove()


@app.route("/")
def index():
    return render_template("index.html", name="alex")


if __name__ == "__main__":
    app.run(debug=os.environ.get("ENVIRONMENT") == "local")
