from flask import Blueprint, redirect, url_for, render_template, flash, request
from flask_login import current_user, login_required, login_user, logout_user
import base64
from io import BytesIO
from .. import bcrypt
from werkzeug.utils import secure_filename
from ..forms import RegistrationForm, LoginForm, UpdateUsernameForm, UpdateProfilePicForm
from ..models import User
from ..quiz_data import DISPLAY_NAMES

users = Blueprint("users", __name__)

""" ************ User Management views ************ """


# TODOne: implement
@users.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("quiz.index"))

    form = RegistrationForm()
    if form.validate_on_submit():
        hashed = bcrypt.generate_password_hash(form.password.data).decode("utf-8")
        user = User(username=form.username.data, email=form.email.data, password=hashed)
        user.save()
        return redirect(url_for("users.login"))

    return render_template(
            "register.html",
            form=form
        )


# TODOne: implement
@users.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
            return redirect(url_for("quiz.index"))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.objects(username=form.username.data).first()
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            login_user(user)
            return redirect(url_for("users.account"))
        else:
            flash("Username or password incorrect. Please try again.")
    return render_template("login.html", form=form)

# TODOne: implement
@users.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("quiz.index"))


@users.route("/account", methods=["GET", "POST"])
@login_required
def account():
    update_username_form = UpdateUsernameForm()
    update_profile_pic_form = UpdateProfilePicForm()
    if request.method == "POST":
        if update_username_form.submit_username.data and update_username_form.validate():
            # TODO DONE: handle update username form submit
            current_user.username = update_username_form.username.data
            current_user.save()
            return redirect(url_for("users.account"))

        if update_profile_pic_form.submit_picture.data and update_profile_pic_form.validate():
            image = update_profile_pic_form.picture.data
            if current_user.profile_pic.get():
                current_user.profile_pic.replace(image, content_type=image.content_type)
            else:
                current_user.profile_pic.put(image, content_type=image.content_type)
            current_user.save()
            return redirect(url_for("users.account"))

    # TODO DONE: handle get requests
    profile_pic = None
    if current_user.profile_pic.get() is not None:
        bytes_im = BytesIO(current_user.profile_pic.read())
        profile_pic = base64.b64encode(bytes_im.getvalue()).decode()

    return render_template(
        "account.html",
        update_username_form=update_username_form,
        update_profile_pic_form=update_profile_pic_form,
        image=profile_pic,
        winner=DISPLAY_NAMES.get(current_user.quiz_winner),
    )
