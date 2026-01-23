from flask import Blueprint, render_template, request, redirect, session, url_for, jsonify, flash
from app.models.user import User
from app.models.word import Word


SiteBP = Blueprint("site", __name__)


@SiteBP.route("/")
def home():
    # Get one random word to show in home page
    word = Word.get_random_word()
    # Render home page
    return render_template("site/home.html", data=word)


@SiteBP.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username").strip()
        password = request.form.get("password")
        # Authenticates the user
        user = User.authenticate(username, password)
        # Check errors
        if user:
            # Clears previous sessions for security reasons.
            session.clear()
            # Remember which user has logged in
            session["user_id"] = user["id"]
            session["fullname"] = user["fullname"]
            session["username"] = user["username"]
            session["mylevel"] = user["my_level"] or "RANDOM"
            # Redirect user to dashboard
            return redirect(url_for("user.dashboard"))
        else:
            # Record a message and the type in the session.
            flash("Invalid credentials", "error")
            # return to login page
            return render_template("site/login.html")

    return render_template("site/login.html")


@SiteBP.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        error = None
        fullname = request.form.get("fullname").strip().title()
        username = request.form.get("username").strip()
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        if not fullname or not username or not password:
            error = "All fields in the form are required"

        if password != confirmation:
            error = "The passwords do not match"

        if User.find_by_username(username):
            error = "User already registered"

        if error:
            # Record a message and the type in the session.
            flash(error, "error")
            # return to login page
            return render_template("site/register.html")

        user = User.create(fullname, username, password)
        # Record a message and the type in the session.
        flash(user["message"], user["type"])
        if user["type"] == "success":
            # Return to page and show errors
            return redirect(url_for("site.login"))
        else:
            # Return to page and show errors
            return redirect(url_for("site.register"))

    return render_template("site/register.html")


@SiteBP.route("/logout")
def logout():
    """Log user out"""
    # Forget any user
    session.clear()
    # Redirect user to home
    return redirect(url_for("site.home"))


@SiteBP.route("/check-username")
def check_username_exists():
    """Check if already exist new user"""
    sessionUserName = session.get("username")
    username = request.args.get("username")
    # Check error
    if not username:
        return jsonify({"error": "Missing username parameter"}), 400

    # Check error
    if username == sessionUserName:
        return jsonify(False)

    # Get user data
    user = User.find_by_username(username)
    # Return if exists
    return jsonify(bool(user))
