from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask import session

from config import Config

db = SQLAlchemy()

app = Flask(__name__, template_folder='../Frontend/templates', static_folder='../Frontend/static')

app.config.from_object(Config)

db.init_app(app)

# ==========================
# Import Models
# ==========================

from models.user import User
from models.document import Document
from models.question import Question
from models.export import Export

# ==========================
# Import Blueprints
# ==========================

from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from routes.upload import upload_bp
from routes.export import export_bp

# ==========================
# Register Blueprints
# ==========================

app.register_blueprint(
    auth_bp
)

app.register_blueprint(
    dashboard_bp
)

app.register_blueprint(
    upload_bp
)

app.register_blueprint(
    export_bp
)

# ==========================
# Create Database Tables
# ==========================

with app.app_context():

    db.create_all()

# ==========================
# Before Request
# ==========================

@app.before_request
def check_session():

    public_routes = [

        "/",

        "/login",

        "/register"

    ]

# ==========================
# Context Processor
# ==========================

@app.context_processor
def inject_user():

    return {

        "username":
        session.get(
            "username"
        )

    }

# ==========================
# Health Check
# ==========================

@app.route(
    "/health"
)
def health():

    return {

        "status":
        "success",

        "message":
        "MCQ Converter Running",

        "database":
        "connected"

    }

# ==========================
# Error Pages
# ==========================

@app.errorhandler(404)
def page_not_found(error):

    return {

        "error":
        "Page Not Found"

    },404

@app.errorhandler(500)
def internal_error(error):

    return {

        "error":
        "Internal Server Error"

    },500

# ==========================
# Main
# ==========================

if __name__ == "__main__":

    app.run(

        host="0.0.0.0",

        port=5000,

        debug=True

    )