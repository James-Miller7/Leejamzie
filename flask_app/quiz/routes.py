import base64
from flask import Blueprint, render_template, request, flash
from flask_login import login_required
from ..models import User, Review
from ..quiz_data import QUESTIONS, DISPLAY_NAMES, score_answers

quiz_bp = Blueprint("quiz", __name__)

@quiz_bp.route("/")
def index():
    return render_template("index.html")

@quiz_bp.route("/user/<username>")
def user_detail(username):
    user = User.objects(username=username).first()
    if user is None:
        return render_template("user_detail.html", error="User not found",
                               username=username, reviews=[], image=None)
    image = None
    if user.profile_pic.get() is not None:
        image = base64.b64encode(user.profile_pic.read()).decode()
    return render_template("user_detail.html", username=username,
                           reviews=Review.objects(commenter=user), image=image)

@quiz_bp.route("/quiz", methods=["GET", "POST"])
@login_required
def quiz():
    if request.method == "POST":
        answers = {q["id"]: request.form.get(q["id"]) for q in QUESTIONS}
        if None in answers.values():
            flash("Please answer every question.")
            return render_template("quiz.html", questions=QUESTIONS, selected=answers)
        winner, scores = score_answers(answers)
        return render_template("result.html", winner=DISPLAY_NAMES[winner],
                               scores=scores, names=DISPLAY_NAMES)
    return render_template("quiz.html", questions=QUESTIONS, selected={})