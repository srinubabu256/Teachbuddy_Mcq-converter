import os

from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import session
from flask import flash
from flask import current_app

from werkzeug.utils import secure_filename

from app import db

from models.document import Document
from models.question import Question
from models.export import Export

from services.docx_reader import DocxReader
from services.mcq_parser import MCQParser
from services.excel_generator import ExcelGenerator

upload_bp = Blueprint(
    "upload",
    __name__
)

ALLOWED_EXTENSIONS = {
    "docx",
    "pdf"
}

# ==========================
# File Validation
# ==========================

def allowed_file(filename):

    return (

        "." in filename

        and

        filename.rsplit(
            ".",
            1
        )[1].lower()

        in ALLOWED_EXTENSIONS

    )

# ==========================
# Upload Page
# ==========================

@upload_bp.route(
    "/upload",
    methods=["GET","POST"]
)
def upload():

    if "user_id" not in session:

        return redirect(
            url_for(
                "auth.login"
            )
        )

    if request.method == "POST":

        if "files" not in request.files:

            flash(
                "No File Selected"
            )

            return redirect(
                request.url
            )

        files = request.files.getlist(
            "files"
        )

        for file in files:

            if file.filename == "":

                continue

            if not allowed_file(
                file.filename
            ):

                flash(
                    "Invalid File Type"
                )

                continue

            filename = secure_filename(
                file.filename
            )

            upload_folder = (
                current_app.config[
                    "UPLOAD_FOLDER"
                ]
            )

            os.makedirs(
                upload_folder,
                exist_ok=True
            )

            file_path = os.path.join(
                upload_folder,
                filename
            )

            file.save(
                file_path
            )

            document = Document(

                file_name=filename,

                original_file_name=
                filename,

                uploaded_by=
                session["user_id"],

                file_path=file_path,

                file_type="DOCX"

            )

            db.session.add(
                document
            )

            db.session.commit()

            # ==================
            # Read Document
            # ==================

            lines = (
                DocxReader.read_docx(
                    file_path
                )
            )

            # ==================
            # Parse Questions
            # ==================

            questions = (
                MCQParser.parse(
                    lines
                )
            )

            total_questions = 0

            for q in questions:

                question = Question(

                    document_id=
                    document.id,

                    question_text=
                    q["question_text"],

                    option_a=
                    q["option_a"],

                    option_b=
                    q["option_b"],

                    option_c=
                    q["option_c"],

                    option_d=
                    q["option_d"],

                    correct_option=
                    q["correct_option"]

                )

                db.session.add(
                    question
                )

                total_questions += 1

            document.total_questions = (
                total_questions
            )

            db.session.commit()

            # ==================
            # Generate Excel
            # ==================

            output_folder = (
                current_app.config[
                    "OUTPUT_FOLDER"
                ]
            )

            os.makedirs(
                output_folder,
                exist_ok=True
            )

            excel_name = (

                filename
                .replace(
                    ".docx",
                    ""
                )

                + ".xlsx"

            )

            excel_path = (
                os.path.join(
                    output_folder,
                    excel_name
                )
            )

            ExcelGenerator.generate_excel(

                questions,

                excel_path

            )

            export = Export(

                document_id=
                document.id,

                excel_file_name=
                excel_name,

                excel_file_path=
                excel_path,

                total_questions=
                total_questions,

                generated_by=
                session["user_id"]

            )

            db.session.add(
                export
            )

            db.session.commit()

        flash(
            "File Processed Successfully"
        )

        return redirect(
            url_for(
                "dashboard.dashboard"
            )
        )

    return render_template(
        "upload.html"
    )

# ==========================
# Preview Questions
# ==========================

@upload_bp.route(
    "/preview"
)
def preview():

    if "user_id" not in session:

        return redirect(
            url_for(
                "auth.login"
            )
        )

    questions = (
        Question.query.all()
    )

    return render_template(

        "preview.html",

        questions=questions

    )

# ==========================
# Upload History
# ==========================

@upload_bp.route(
    "/history"
)
def history():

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
        .all()
    )

    return render_template(

        "history.html",

        history=documents

    )

# ==========================
# Upload Health Check
# ==========================

@upload_bp.route(
    "/upload-health"
)
def upload_health():

    return {

        "status":
        "success",

        "service":
        "upload",

        "message":
        "Upload Service Running"

    }