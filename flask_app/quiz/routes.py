import base64
from io import BytesIO

import matplotlib

matplotlib.use("Agg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_agg import FigureCanvasAgg
from flask import Blueprint, render_template, request, flash, redirect, url_for, session
from flask_login import current_user, login_required
from ..models import User, Review
from ..quiz_data import QUESTIONS, DISPLAY_NAMES, score_answers

quiz_bp = Blueprint("quiz", __name__)


def make_score_chart(percentages, names):
    figure = Figure(figsize=(6, 3))
    axis = figure.subplots()
    labels = [names[member] for member in percentages]
    values = [percentages[member] for member in percentages]
    bars = axis.barh(labels, values, color=["#60a5fa", "#34d399", "#f59e0b"])
    axis.set_xlim(min(0, min(values)), max(100, max(values)))
    axis.set_xlabel("Weighted score (%)")
    axis.set_title("How much you are like each of us!!")
    axis.bar_label(bars, fmt="%.0f%%", padding=3)
    figure.tight_layout()

    canvas = FigureCanvasAgg(figure)
    buffer = BytesIO()
    canvas.print_png(buffer)
    return base64.b64encode(buffer.getvalue()).decode()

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
    if num == 1 and request.method == "GET":
        session["answers"] = {}
    if len(session.get("answers", {})) < num - 1:
        return redirect(url_for("quiz.quiz", num=len(session.get("answers", {})) + 1))
    if request.method == "POST":
        answers = {q["id"]: request.form.get(q["id"]) for q in questions}
        if None in answers.values():
            flash("Please answer every question.")
            return render_template("quiz.html", questions=questions, selected=answers)
        session["answers"] = session.get("answers", {}) | answers
        if num < len(QUESTIONS):
            return redirect(url_for("quiz.quiz", num=num + 1))
        winner, scores, blurb, percentages = score_answers(session["answers"])
        current_user.quiz_winner = winner
        current_user.save()
        chart = make_score_chart({m: max(0, s * 100) for m, s in scores.items()}, DISPLAY_NAMES)
        return render_template("result.html", winner=DISPLAY_NAMES[winner],
                               scores=scores, names=DISPLAY_NAMES, blurb=blurb,
                               chart=chart)
    return render_template("quiz.html", questions=questions, selected={})