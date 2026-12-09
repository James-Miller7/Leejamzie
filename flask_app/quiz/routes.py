import base64
from flask import Blueprint, render_template
from ..models import User, Review

quiz = Blueprint("quiz", __name__)

@quiz.route("/")
def index():
    return render_template("index.html")

@quiz.route("/user/<username>")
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