from flask import Blueprint
from flask import send_file
from flask import redirect
from flask import url_for
from flask import session
from flask import flash
from flask import render_template

from app import db

from models.export import Export

export_bp = Blueprint(
    "export",
    __name__
)

# ==========================
# Export History
# ==========================

@export_bp.route(
    "/exports"
)
def exports():

    if "user_id" not in session:

        return redirect(
            url_for(
                "auth.login"
            )
        )

    export_list = (
        Export.query
        .order_by(
            Export.generated_date.desc()
        )
        .all()
    )

    return render_template(

        "history.html",

        history=export_list

    )

# ==========================
# Download Excel File
# ==========================

@export_bp.route(
    "/download/<int:export_id>"
)
def download(export_id):

    if "user_id" not in session:

        return redirect(
            url_for(
                "auth.login"
            )
        )

    export = Export.query.get(
        export_id
    )

    if not export:

        flash(
            "Export File Not Found"
        )

        return redirect(
            url_for(
                "export.exports"
            )
        )

    export.download_count += 1

    db.session.commit()

    return send_file(

        export.excel_file_path,

        as_attachment=True,

        download_name=
        export.excel_file_name

    )

# ==========================
# Export Details
# ==========================

@export_bp.route(
    "/export/<int:export_id>"
)
def export_details(export_id):

    if "user_id" not in session:

        return redirect(
            url_for(
                "auth.login"
            )
        )

    export = Export.query.get_or_404(
        export_id
    )

    return render_template(

        "export_details.html",

        export=export

    )

# ==========================
# Delete Export
# ==========================

@export_bp.route(
    "/delete-export/<int:export_id>"
)
def delete_export(export_id):

    if "user_id" not in session:

        return redirect(
            url_for(
                "auth.login"
            )
        )

    export = Export.query.get(
        export_id
    )

    if not export:

        flash(
            "Export Not Found"
        )

        return redirect(
            url_for(
                "export.exports"
            )
        )

    db.session.delete(
        export
    )

    db.session.commit()

    flash(
        "Export Deleted Successfully"
    )

    return redirect(
        url_for(
            "export.exports"
        )
    )

# ==========================
# Export Statistics
# ==========================

@export_bp.route(
    "/export-stats"
)
def export_stats():

    if "user_id" not in session:

        return redirect(
            url_for(
                "auth.login"
            )
        )

    total_exports = (
        Export.query.count()
    )

    total_downloads = 0

    exports = Export.query.all()

    for item in exports:

        total_downloads += (
            item.download_count
        )

    stats = {

        "total_exports":
        total_exports,

        "total_downloads":
        total_downloads

    }

    return stats

# ==========================
# Recent Exports
# ==========================

@export_bp.route(
    "/recent-exports"
)
def recent_exports():

    if "user_id" not in session:

        return redirect(
            url_for(
                "auth.login"
            )
        )

    recent = (
        Export.query
        .order_by(
            Export.generated_date.desc()
        )
        .limit(10)
        .all()
    )

    return render_template(

        "history.html",

        history=recent

    )

# ==========================
# Health Check
# ==========================

@export_bp.route(
    "/export-health"
)
def export_health():

    return {

        "status":
        "success",

        "service":
        "export",

        "message":
        "Export Service Running"

    }

# ==========================
# Generate Excel (Preview)
# ==========================

@export_bp.route(
    "/generate-excel"
)
def generate_excel():

    if "user_id" not in session:

        return redirect(
            url_for(
                "auth.login"
            )
        )

    latest_export = (
        Export.query
        .filter_by(
            generated_by=session["user_id"]
        )
        .order_by(
            Export.generated_date.desc()
        )
        .first()
    )

    if latest_export:

        return redirect(
            url_for(
                "export.download",
                export_id=latest_export.id
            )
        )

    flash(
        "No Excel files found. Please upload a document first."
    )

    return redirect(
        url_for(
            "dashboard.dashboard"
        )
    )