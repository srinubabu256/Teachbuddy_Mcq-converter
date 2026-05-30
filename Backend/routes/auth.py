from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import session
from flask import flash

from app import db
from models.user import User

auth_bp = Blueprint(
    "auth",
    __name__
)

# ==========================
# Home
# ==========================

@auth_bp.route("/")
def home():

    if "user_id" in session:

        return redirect(
            url_for(
                "dashboard.dashboard"
            )
        )

    return redirect(
        url_for(
            "auth.login"
        )
    )

# ==========================
# Login
# ==========================

@auth_bp.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "POST":

        username = request.form.get(
            "username"
        )

        password = request.form.get(
            "password"
        )

        user = User.query.filter_by(
            username=username
        ).first()

        if not user:

            flash(
                "Username Not Found"
            )

            return render_template(
                "login.html"
            )

        if user.password != password:

            flash(
                "Invalid Password"
            )

            return render_template(
                "login.html"
            )

        if user.status != "ACTIVE":

            flash(
                "User Account Disabled"
            )

            return render_template(
                "login.html"
            )

        session["user_id"] = user.id

        session["username"] = user.username

        session["role"] = user.role

        flash(
            "Login Successful"
        )

        return redirect(
            url_for(
                "dashboard.dashboard"
            )
        )

    return render_template(
        "login.html"
    )

# ==========================
# Register
# ==========================

@auth_bp.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "POST":

        username = request.form.get(
            "username"
        )

        email = request.form.get(
            "email"
        )

        password = request.form.get(
            "password"
        )

        existing_user = User.query.filter(
            (
                User.username == username
            )
            |
            (
                User.email == email
            )
        ).first()

        if existing_user:

            flash(
                "User Already Exists"
            )

            return redirect(
                url_for(
                    "auth.register"
                )
            )

        new_user = User(

            username=username,

            email=email,

            password=password,

            role="ADMIN"

        )

        db.session.add(
            new_user
        )

        db.session.commit()

        flash(
            "Registration Successful"
        )

        return redirect(
            url_for(
                "auth.login"
            )
        )

    return render_template(
        "register.html"
    )

# ==========================
# Logout
# ==========================

@auth_bp.route(
    "/logout"
)
def logout():

    session.clear()

    flash(
        "Logged Out Successfully"
    )

    return redirect(
        url_for(
            "auth.login"
        )
    )

# ==========================
# Profile
# ==========================

@auth_bp.route(
    "/profile"
)
def profile():

    if "user_id" not in session:

        return redirect(
            url_for(
                "auth.login"
            )
        )

    user = User.query.get(
        session["user_id"]
    )

    return render_template(
        "profile.html",
        user=user
    )

# ==========================
# Change Password
# ==========================

@auth_bp.route(
    "/change-password",
    methods=["GET", "POST"]
)
def change_password():

    if "user_id" not in session:

        return redirect(
            url_for(
                "auth.login"
            )
        )

    if request.method == "POST":

        current_password = request.form.get(
            "current_password"
        )

        new_password = request.form.get(
            "new_password"
        )

        user = User.query.get(
            session["user_id"]
        )

        if user.password != current_password:

            flash(
                "Current Password Incorrect"
            )

            return redirect(
                url_for(
                    "auth.change_password"
                )
            )

        user.password = new_password

        db.session.commit()

        flash(
            "Password Updated Successfully"
        )

        return redirect(
            url_for(
                "dashboard.dashboard"
            )
        )

    return render_template(
        "change_password.html"
    )