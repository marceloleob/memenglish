import re
from flask import session, redirect, url_for
from functools import wraps
from datetime import datetime


EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")


def login_required(f):
    """
    Decorate routes to require login.

    https://flask.palletsprojects.com/en/latest/patterns/viewdecorators/
    """

    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)

    return decorated_function


def badge_color(level: str):
    colors = {
        'A1': '--yellow-dark',
        'A2': '--yellow-dark',
        'B1': '--green-dark',
        'B2': '--green-dark',
        'C1': '--red-dark',
        'C2': '--red-dark',
        'RANDOM': '--gray-500',
    }

    return colors.get(level)


def bg_badge_color(level: str):
    colors = {
        'A1': '--bg-yellow-light',
        'A2': '--bg-yellow-light',
        'B1': '--bg-green-light',
        'B2': '--bg-green-light',
        'C1': '--bg-red-light',
        'C2': '--bg-red-light',
        'RANDOM': '--gray-100',
    }

    return colors.get(level)


def days_since_last_seen(lastSeenAt):
    delta = datetime.now() - datetime.fromisoformat(lastSeenAt)

    days = delta.days

    if days >= 1:
        return f"{days} days ago"

    hours = delta.seconds // 3600

    if hours >= 1:
        return f"{hours} hours ago"

    minutes = delta.seconds // 60
    return f"{minutes} minutes ago"


def is_valid_email(email):
    if not email:
        return False

    email = email.strip()

    if EMAIL_REGEX.fullmatch(email):
        return True

    return False
