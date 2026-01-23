import requests
from flask import Blueprint, flash, render_template, session, request, redirect, url_for, jsonify
from datetime import datetime
from app.helpers import login_required, is_valid_email
from app.models.user_word import UserWord
from app.models.user import User
from app.models.word import Word


UserBP = Blueprint("user", __name__)


@UserBP.route("/dashboard")
@login_required
def dashboard():
    """ Calculates all the data for rendering on the dashboard """
    userId = session.get("user_id")

    # Total de palavras cadastradas no sistema
    totalWords = Word.get_total_words()
    # Total de palavras que o usuário já interagiu
    totalUserWords = UserWord.get_total_user_words(userId)
    # Total de palavras que o usuário interagiu esta semana
    totalUserWordsThisWeek = UserWord.get_weekly_new_words(userId)
    # Total de dias que o usuário está jogando FlashCards
    totalUserDaysStreak = UserWord.get_days_streak(userId)
    # Total de palavras por status (Know, Unknown, Review)
    totalUserWordsByStatus = UserWord.get_total_by_status(userId, totalUserWords)
    # Ultimas 4 palavras
    recentWords = Word.get_recent_words(userId, 4)

    overallMasteryPercent = 0
    if totalUserWords > 0 and totalWords > 0:
        overallMasteryPercent = round((totalUserWords / totalWords) * 100, 1)

    totalKnowByOverallMasteryPercent = 0
    if totalUserWordsByStatus['know'] > 0 and totalWords > 0:
        totalKnowByOverallMasteryPercent = round(
            (totalUserWordsByStatus['know'] / totalWords) * 100, 1)

    totalUserWordsNeedsReview = totalUserWordsByStatus['unknown'] + totalUserWordsByStatus['review']
    totalUserWordsNeedsReviewPercent = 0
    if totalUserWordsNeedsReview > 0 and totalWords > 0:
        totalUserWordsNeedsReviewPercent = round((totalUserWordsNeedsReview / totalWords) * 100, 1)

    context = {
        'totalWords': totalWords,
        'totalUserWords': totalUserWords,
        'totalUserWordsThisWeek': totalUserWordsThisWeek,
        'totalUserDaysStreak': totalUserDaysStreak,
        'totalUserWordsKnow': totalUserWordsByStatus['know'],
        'totalUserWordsUnknown': totalUserWordsByStatus['unknown'],
        'totalUserWordsReview': totalUserWordsByStatus['review'],
        'totalUserWordsNeedsReview': totalUserWordsNeedsReview,
        'totalUserWordsKnowPercent': totalUserWordsByStatus['know_percent'],
        'overallMasteryPercent': overallMasteryPercent,
        'totalKnowByOverallMasteryPercent': totalKnowByOverallMasteryPercent,
        'totalUserWordsNeedsReviewPercent': totalUserWordsNeedsReviewPercent,
        'recentWords': recentWords,
    }

    return render_template("user/dashboard.html", **context)


@UserBP.route("/flashcard")
@login_required
def flashcard():
    """ User Flashcards """
    userId = session.get("user_id")
    # Return user data
    user = User.find_by_user_id(userId)

    return render_template("user/flashcard.html", dailyGoal=user["daily_goal"])


@UserBP.route("/flashcard/next", methods=["GET"])
@login_required
def flashcardnext():
    """ Get next sorted card """
    userId = session.get("user_id")
    myLevel = session.get("mylevel")

    data = Word.get_random(userId, myLevel)

    if data is None:
        return jsonify({"word": None, "message": "Congratulations! You memorized all the words!"})

    return jsonify({
        "word": {
            'id': data['word'].id,
            'word': data['word'].word,
            'translation': data['word'].translation,
            'example': data['word'].example,
            'level': data['word'].level,
        }
    })


@UserBP.route("/flashcard/save", methods=["POST"])
@login_required
def flashcardsave():
    """ Save answer from user flashcard """
    userId = session.get("user_id")
    wordId = request.form.get("word_id", type=int)
    status = request.form.get("status")

    validActions = ['know', 'unknown', 'review']
    if not all([wordId, status]) or status not in validActions:
        return jsonify({"success": False, "message": "Invalid status parameters"}), 400

    save = UserWord.save_answer(userId, wordId, status)
    if save:
        return jsonify({"success": True, "message": "Progress saved"})
    else:
        return jsonify({"success": False, "message": "Internal error while saving to the database"}), 500


@UserBP.route("/words", methods=["GET"])
@login_required
def words():
    """ Lists all the words the user has encountered in the game """
    userId = session.get("user_id")
    page = request.args.get('page', 1, type=int)
    perPage = request.args.get('per_page', 10, type=int)
    orderBy = request.args.get('order_by', 'seen_desc')
    level = request.args.get('level', None)
    status = request.args.get('status', None)

    pagination = UserWord.get_user_words_paginated(
        userId,
        page,
        perPage,
        orderBy,
        level,
        status
    )

    previousUrl = url_for(
        'user.words',
        page=pagination["current_page"] - 1,
        level=level,
        status=status,
        order_by=orderBy,
        per_page=perPage
    )
    nextUrl = url_for(
        'user.words',
        page=pagination["current_page"] + 1,
        level=level,
        status=status,
        order_by=orderBy,
        per_page=perPage
    )
    url = url_for(
        'user.words',
        level=level,
        status=status,
        order_by=orderBy,
        per_page=perPage
    )

    return render_template(
        "user/words.html",
        words=pagination['words'],
        url=url,
        pagination=pagination,
        previousUrl=previousUrl,
        nextUrl=nextUrl,
        level=level,
        status=status,
        orderBy=orderBy,
        page=page,
        perPage=perPage
    )


@UserBP.route("/words/detail/<word>", methods=["GET"])
@login_required
def word_details(word):
    """ Shows all the details of a word """

    if not word or len(word) > 50:
        return jsonify({"error": "Invalid word"}), 400

    # Get the details of the word.
    wordData = Word.get_word_details(word)
    print(f"DEBUG: wordData -> {wordData}")
    if not wordData:
        return jsonify({"error": f"Word {word} not found"}), 400

    # Integration with External API (Free Dictionary API)
    dictionaryAPI = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"

    apiData = {}

    try:
        response = requests.get(dictionaryAPI, timeout=5)
        if response.status_code == 200:
            apiData = response.json()
        else:
            apiData["error"] = f"Could not fetch external data, status => {response.status_code}"

    except requests.exceptions.RequestException as e:
        apiData["error"] = f"API connection error: {e}"

    details = {
        "word_data": wordData,
        "api_data": apiData
    }

    return jsonify(details)


@UserBP.route("/profile")
@login_required
def profile():
    """ User Settings """
    userId = session.get("user_id")

    # Return user data
    profile = User.find_by_user_id(userId)
    # Total de palavras que o usuário já interagiu
    totalUserWords = UserWord.get_total_user_words(userId)
    # Total de dias que o usuário está jogando FlashCards
    totalUserDaysStreak = UserWord.get_days_streak(userId)
    # Convert a string from the database into a datetime object.
    createdAt = datetime.strptime(profile['created_at'].split('.')[0], '%Y-%m-%d %H:%M:%S')
    # Format to (From: "January 2024")
    memberSince = createdAt.strftime('%B %Y')

    context = {
        'user': profile,
        'memberSince': memberSince,
        'totalUserWords': totalUserWords,
        'totalUserDaysStreak': totalUserDaysStreak,
    }

    return render_template("user/profile.html", **context)


@UserBP.route("/profile/update/personal-information", methods=["POST"])
@login_required
def personal_information():
    """ Update Personal Information """
    userId = session.get("user_id")
    sessionUserName = session.get("username")

    error = None
    fullname = request.form.get("fullname").strip().title()
    username = request.form.get("username").strip()
    email = request.form.get("email")

    if not fullname or not username or not email:
        error = "Personal Information fields are required"

    if username != sessionUserName:
        if User.find_by_username(username):
            error = "User already registered"

    if not is_valid_email(email):
        error = "Invalid email format"

    if error:
        # Catches error
        flash(error, "error")
        # Return to page and show errors
        return redirect(url_for("user.profile"))

    response = User.update_personal_information(userId, fullname, username, email)
    # Record a message and the type in the session.
    flash(response["message"], response["type"])

    if response["type"] == "success":
        # Return to page and show errors
        return redirect(url_for("user.dashboard"))
    else:
        # Return to page and show errors
        return redirect(url_for("user.profile"))


@UserBP.route("/profile/update/change-password", methods=["POST"])
@login_required
def change_password():
    """ Update User's Password """
    userId = session.get("user_id")

    error = None
    current_password = request.form.get("current_password")
    new_password = request.form.get("new_password")
    confirm_new_password = request.form.get("confirm_new_password")

    if not current_password or not new_password or not confirm_new_password:
        error = "Change Password fields are required"

    if new_password != confirm_new_password:
        error = "New password and confirmation do not match"

    if not User.authenticate_new_password(userId, current_password):
        error = "Incorrect current password"

    if error:
        # Catches error
        flash(error, "error")
        # Return to page and show errors
        return redirect(url_for("user.profile"))

    response = User.update_new_password(userId, new_password)
    # Record a message and the type in the session.
    flash(response["message"], response["type"])

    if response["type"] == "success":
        # Return to page and show errors
        return redirect(url_for("user.dashboard"))
    else:
        # Return to page and show errors
        return redirect(url_for("user.profile"))


@UserBP.route("/profile/update/preferences", methods=["POST"])
@login_required
def update_preferences():
    """ Update User's Preferences """
    userId = session.get("user_id")

    myLevel = request.form.get("my_level")
    dailyGoal = request.form.get("daily_goal")
    emailNotifications = request.form.get("email_notifications")
    dailyReminder = request.form.get("daily_reminder")

    response = User.update_preferences(userId, myLevel, dailyGoal, emailNotifications, dailyReminder)

    # Record a message and the type in the session.
    flash(response["message"], response["type"])

    if response["type"] == "success":
        # Return to page and show errors
        return redirect(url_for("user.dashboard"))
    else:
        # Return to page and show errors
        return redirect(url_for("user.profile"))


@UserBP.route("/profile/delete-account", methods=["POST"])
@login_required
def delete_account():
    """ Delete User's Account """
    userId = session.get("user_id")

    if User.delete_user(userId):
        # Clear user session
        session.clear()
        # Record a message and the type in the session.
        flash("Your account has been permanently deleted", "success")
        # Return to page and show errors
        return redirect(url_for("site.home"))
    else:
        # Record a message and the type in the session.
        flash("We couldn't delete your account at this moment", "success")
        # Return to page and show errors
        return redirect(url_for("user.profile"))
