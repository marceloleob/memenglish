import os
import sqlite3
from dotenv import load_dotenv
from flask import Flask, render_template, g
from flask_session import Session
from datetime import datetime
from app.helpers import badge_color, bg_badge_color


load_dotenv()


CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.abspath(os.path.join(CURRENT_DIR, os.pardir))

CONFIG_DIR = os.path.join(BASE_DIR, 'config')
DB_NAME = os.path.join(BASE_DIR, "memenglish.db")


def get_db():
    """ Opens a new connection to the database if one doesn't already exist """
    if "db" not in g:
        # Open the connection
        connection = sqlite3.connect(
            DB_NAME,
            detect_types=sqlite3.PARSE_DECLTYPES
        )
        # Configures to return rows as Row objects
        connection.row_factory = sqlite3.Row
        # Stores the connection in the global context
        g.db = connection

    return g.db


def close_db(e=None):
    """ Close the connection to the database if one exists """
    # Take the stored connection and remove it from g
    db = g.pop('db', None)
    # Close the connection
    if db is not None:
        db.close()


def create_app():
    """ Creates the basics app settings """
    # Configure application
    app = Flask(
        __name__,
        template_folder=os.path.join(BASE_DIR, 'resources', 'views'),
        static_folder=os.path.join(BASE_DIR, 'resources', 'static')
    )

    # Configure secret key
    app.secret_key = os.getenv('SECRET_KEY', 'chave-padrao-dev')

    # Configure session to use filesystem (instead of signed cookies)
    app.config["SESSION_PERMANENT"] = False
    app.config["SESSION_TYPE"] = "filesystem"

    # Custom filter
    app.jinja_env.filters["level_badge"] = badge_color
    app.jinja_env.filters["level_bg_badge"] = bg_badge_color

    Session(app)

    # Register the close_db function to be called after each request.
    app.teardown_appcontext(close_db)

    # Import controllers
    from app.routes.site_routes import SiteBP
    from app.routes.user_routes import UserBP

    # Register Blueprints
    app.register_blueprint(SiteBP)
    app.register_blueprint(UserBP)

    @app.after_request
    def after_request(response):
        """Ensure responses aren't cached"""
        response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
        response.headers["Expires"] = 0
        response.headers["Pragma"] = "no-cache"
        return response

    @app.errorhandler(404)
    def not_found(e):
        return render_template("site/404.html"), 404

    @app.context_processor
    def inject_now():
        return {"now": datetime.utcnow()}

    return app
