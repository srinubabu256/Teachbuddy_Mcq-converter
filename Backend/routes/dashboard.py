from flask import Blueprint
from flask import render_template
from flask import session
from flask import redirect
from flask import url_for

from models.document import Document
from models.question import Question
from models.export import Export

dashboard_bp = Blueprint(
    "dashboard",
    __name__
)

# ==========================
# Dashboard
# ==========================

@dashboard_bp.route(
    "/dashboard"
)
def dashboard():

    if "user_id" not in session:

        return redirect(
            url_for(
                "auth.login"
            )
        )

    total_documents = (
        Document.query.count()
    )

    total_questions = (
        Question.query.count()
    )

    total_exports = (
        Export.query.count()
    )

    recent_documents = (
        Document.query
        .order_by(
            Document.upload_date.desc()
        )
        .limit(10)
        .all()
    )

    return render_template(

        "dashboard.html",

        total_documents=
        total_documents,

        total_questions=
        total_questions,

        total_exports=
        total_exports,

        recent_documents=
        recent_documents

    )

# ==========================
# Dashboard Statistics API
# ==========================

@dashboard_bp.route(
    "/dashboard/stats"
)
def dashboard_stats():

    if "user_id" not in session:

        return redirect(
            url_for(
                "auth.login"
            )
        )

    stats = {

        "total_documents":
        Document.query.count(),

        "total_questions":
        Question.query.count(),

        "total_exports":
        Export.query.count()

    }

    return stats

# ==========================
# Recent Uploads
# ==========================

@dashboard_bp.route(
    "/recent-uploads"
)
def recent_uploads():

    if "user_id" not in session:

        return redirect(
            url_for(
                "auth.login"
            )
        )

    documents = (
        Document.query
        .order_by(
            Document.upload_date.desc()
        )
        .limit(20)
        .all()
    )

    return render_template(

        "history.html",

        history=documents

    )

# ==========================
# System Summary
# ==========================

@dashboard_bp.route(
    "/summary"
)
def summary():

    if "user_id" not in session:

        return redirect(
            url_for(
                "auth.login"
            )
        )

    total_documents = (
        Document.query.count()
    )

    total_questions = (
        Question.query.count()
    )

    total_exports = (
        Export.query.count()
    )

    summary_data = {

        "documents":
        total_documents,

        "questions":
        total_questions,

        "exports":
        total_exports

    }

    return render_template(

        "summary.html",

        summary=summary_data

    )

# ==========================
# Dashboard Health Check
# ==========================

@dashboard_bp.route(
    "/health"
)
def health():

    return {

        "status":
        "success",

        "message":
        "MCQ Converter Running"

    }