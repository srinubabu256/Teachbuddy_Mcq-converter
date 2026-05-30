from app import db
from datetime import datetime

class Export(db.Model):

    __tablename__ = "exports"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    document_id = db.Column(
        db.Integer,
        db.ForeignKey("documents.id"),
        nullable=False
    )

    excel_file_name = db.Column(
        db.String(255),
        nullable=False
    )

    excel_file_path = db.Column(
        db.String(500),
        nullable=False
    )

    total_questions = db.Column(
        db.Integer,
        default=0
    )

    generated_date = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    generated_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id")
    )

    download_count = db.Column(
        db.Integer,
        default=0
    )

    file_size = db.Column(
        db.String(50)
    )

    export_status = db.Column(
        db.String(20),
        default="GENERATED"
    )

    remarks = db.Column(
        db.Text
    )

    def __init__(
        self,
        document_id,
        excel_file_name,
        excel_file_path,
        total_questions=0,
        generated_by=None
    ):

        self.document_id = document_id

        self.excel_file_name = excel_file_name

        self.excel_file_path = excel_file_path

        self.total_questions = total_questions

        self.generated_by = generated_by

    def increase_download_count(self):

        self.download_count += 1

    def to_dict(self):

        return {

            "id":
            self.id,

            "document_id":
            self.document_id,

            "excel_file_name":
            self.excel_file_name,

            "excel_file_path":
            self.excel_file_path,

            "total_questions":
            self.total_questions,

            "generated_date":
            self.generated_date,

            "generated_by":
            self.generated_by,

            "download_count":
            self.download_count,

            "file_size":
            self.file_size,

            "export_status":
            self.export_status,

            "remarks":
            self.remarks

        }

    def __repr__(self):

        return (
            f"<Export "
            f"{self.excel_file_name}>"
        )