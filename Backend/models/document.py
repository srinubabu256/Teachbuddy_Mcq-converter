from app import db
from datetime import datetime

class Document(db.Model):

    __tablename__ = "documents"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    file_name = db.Column(
        db.String(255),
        nullable=False
    )

    original_file_name = db.Column(
        db.String(255)
    )

    file_path = db.Column(
        db.String(500)
    )

    file_size = db.Column(
        db.String(50)
    )

    file_type = db.Column(
        db.String(20),
        default="DOCX"
    )

    total_questions = db.Column(
        db.Integer,
        default=0
    )

    uploaded_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    upload_date = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    status = db.Column(
        db.String(20),
        default="UPLOADED"
    )

    remarks = db.Column(
        db.Text
    )

    questions = db.relationship(
        "Question",
        backref="document",
        lazy=True,
        cascade="all, delete-orphan"
    )

    exports = db.relationship(
        "Export",
        backref="document",
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __init__(
        self,
        file_name,
        original_file_name,
        uploaded_by,
        file_path=None,
        file_size=None,
        file_type="DOCX"
    ):

        self.file_name = file_name
        self.original_file_name = original_file_name
        self.uploaded_by = uploaded_by
        self.file_path = file_path
        self.file_size = file_size
        self.file_type = file_type

    def __repr__(self):

        return (
            f"<Document "
            f"{self.file_name}>"
        )

    def to_dict(self):

        return {

            "id": self.id,

            "file_name": self.file_name,

            "original_file_name":
            self.original_file_name,

            "file_path":
            self.file_path,

            "file_size":
            self.file_size,

            "file_type":
            self.file_type,

            "total_questions":
            self.total_questions,

            "uploaded_by":
            self.uploaded_by,

            "upload_date":
            self.upload_date,

            "status":
            self.status,

            "remarks":
            self.remarks

        }