import base64
from flask import Blueprint, render_template, request, flash, redirect, url_for, session
from flask_login import current_user, login_required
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
    winner = DISPLAY_NAMES.get(user.quiz_winner) if user.quiz_winner else None
    return render_template("user_detail.html", username=username,
                           reviews=Review.objects(commenter=user), image=image,
                           winner=winner)

@quiz_bp.route("/quiz", methods=["GET", "POST"])
@quiz_bp.route("/quiz/<int:num>", methods=["GET", "POST"])
@login_required
def quiz(num=1):
    questions = QUESTIONS[num - 1:num]
    if request.method == "POST":
        answers = {q["id"]: request.form.get(q["id"]) for q in questions}
        if None in answers.values():
            flash("Please answer every question.")
            return render_template("quiz.html", questions=questions, selected=answers)
        session["answers"] = session.get("answers", {}) | answers
        if num < len(QUESTIONS):
            return redirect(url_for("quiz.quiz", num=num + 1))
        winner, scores, blurb = score_answers(session["answers"])
        current_user.quiz_winner = winner
        current_user.save()
        return render_template("result.html", winner=DISPLAY_NAMES[winner],
                               scores=scores, names=DISPLAY_NAMES, blurb=blurb)
    return render_template("quiz.html", questions=questions, selected={})