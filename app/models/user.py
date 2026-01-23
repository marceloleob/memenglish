import sqlite3
from flask import session
from werkzeug.security import check_password_hash, generate_password_hash
from app import get_db


class User:

    def __init__(self, id=None, fullname=None, username=None, email=None, password_hash=None, my_level=None, daily_goal=None, email_notifications=None, daily_reminder=None):
        self.id = id
        self.fullname = fullname
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.my_level = my_level
        self.daily_goal = daily_goal
        self.email_notifications = email_notifications
        self.daily_reminder = daily_reminder


    @staticmethod
    def create(name, username, password):
        """ Encrypt the password and insert the user into the database """
        db = get_db()
        try:
            db.execute(
                "INSERT INTO users (fullname, username, password_hash) VALUES (?, ?, ?)",
                (name, username, generate_password_hash(password))
            )
            # The data to be saved persists
            db.commit()
            # Return success
            return {"message": "User created successfully!", "type": "success"}
        except Exception as e:
            return {"message": f"Error: {e}", "type": "error"}



    @staticmethod
    def authenticate(username, password):
        """ Method for authenticating a user """
        # Search for the user through the login
        user = User.find_by_username(username)
        # Check the password
        if user and check_password_hash(user["password_hash"], password):
            return user

        return None


    @staticmethod
    def authenticate_new_password(userId, password):
        """ Method for authenticating a new user's password """
        # Search for the user through id
        user = User.find_by_user_id(userId)
        # Check the password
        if user and check_password_hash(user["password_hash"], password):
            return user

        return None


    @staticmethod
    def find_by_username(username):
        """ Search the table for a user by username """
        db = get_db()

        user = db.execute(
            """
            SELECT
                id, fullname, username, email, password_hash, my_level,
                daily_goal, email_notifications, daily_reminder, created_at
            FROM users
            WHERE username = ?
            """,
            (username,)
        ).fetchone()

        if user:
            return dict(user)

        return None


    @staticmethod
    def find_by_user_id(userId):
        """ Get the user's information """
        db = get_db()

        user = db.execute(
            """
            SELECT
                id, fullname, username, email, password_hash, my_level,
                daily_goal, email_notifications, daily_reminder, created_at
            FROM users
            WHERE id = ?
            """,
            (userId,)
        ).fetchone()

        if user:
            return dict(user)

        return None


    @staticmethod
    def update_personal_information(userId, fullname, username, email):
        """ Updates a user's profile information """
        db = get_db()
        # print(f"DEBUG: userId = {userId}, fullname = {fullname}, username = {username}, email = {email}")
        try:
            db.execute(
                """
                UPDATE users
                SET fullname = ?, username = ?, email = ?
                WHERE id = ?
                """,
                (fullname, username, email, userId)
            )
            # The data to be saved persists
            db.commit()
            # Redirect user
            return {"message": "User's info successfully updated!", "type": "success"}

        except sqlite3.IntegrityError:
            # Redirect user
            return {"message": "This username or email address is already in use", "type": "error"}

        except Exception as e:
            # Redirect user
            return {"message": f"Error: {e}", "type": "error"}


    @staticmethod
    def update_new_password(userId, newPassword):
        """ Updates a user's password """
        db = get_db()

        try:
            db.execute(
                """
                UPDATE users
                SET password_hash = ?
                WHERE id = ?
                """,
                (generate_password_hash(newPassword), userId)
            )
            # The data to be saved persists
            db.commit()
            # Return success
            return {"message": "User's password successfully updated!", "type": "success"}

        except Exception as e:
            # Catches generic error
            return {"message": f"Error: {e}", "type": "error"}


    @staticmethod
    def update_preferences(userId, myLevel, dailyGoal, emailNotifications, dailyReminder):
        """ Updates a user's preferences """
        db = get_db()

        try:
            db.execute(
                """
                UPDATE users
                SET my_level = ?, daily_goal = ?, email_notifications = ?, daily_reminder = ?
                WHERE id = ?
                """,
                (myLevel, dailyGoal, emailNotifications, dailyReminder, userId)
            )
            # The data to be saved persists
            db.commit()
            # Set new Level alredy updated
            session["mylevel"] = myLevel
            # Return success
            return {"message": "User's preferences successfully updated!", "type": "success"}

        except Exception as e:
            # Catches generic error
            return {"message": f"Error: {e}", "type": "error"}


    @staticmethod
    def delete_user(userId):
        """ Delete a user """
        db = get_db()

        try:
            # Remove all words of this user
            db.execute("DELETE FROM user_words WHERE user_id = ?", (userId,))
            # Remove this user
            db.execute("DELETE FROM users WHERE id = ?", (userId,))
            # The data to be saved persists
            db.commit()
            # Return success
            return True

        except Exception as e:
            # Rollback this action
            db.rollback()
            # Print error
            print(f"Database error during user deletion for ID {user_id}: {e}")
            # Return error
            return False
