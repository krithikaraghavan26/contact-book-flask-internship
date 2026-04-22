from flask import render_template, session
from app.main import main_bp
from app.utils import login_required

@main_bp.route("/")
@login_required
def dashboard():
    return render_template("home.html", username=session["username"])