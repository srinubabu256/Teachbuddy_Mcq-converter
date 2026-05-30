from app import db
from datetime import datetime

class Question(db.Model):

    __tablename__ = "questions"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    document_id = db.Column(
        db.Integer,
        db.ForeignKey("documents.id"),
        nullable=False
    )

    question_text = db.Column(
        db.Text,
        nullable=False
    )

    option_a = db.Column(
        db.Text,
        nullable=False
    )

    option_b = db.Column(
        db.Text,
        nullable=False
    )

    option_c = db.Column(
        db.Text,
        nullable=False
    )

    option_d = db.Column(
        db.Text,
        nullable=False
    )

    correct_option = db.Column(
        db.String(5),
        nullable=False
    )

    difficulty = db.Column(
        db.String(20),
        default="EASY"
    )

    status = db.Column(
        db.String(20),
        default="ACTIVE"
    )

    explanation = db.Column(
        db.Text
    )

    marks = db.Column(
        db.Integer,
        default=1
    )

    negative_mark = db.Column(
        db.Float,
        default=0
    )

    topic_name = db.Column(
        db.String(100)
    )

    unit_name = db.Column(
        db.String(100)
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    def __init__(
        self,
        document_id,
        question_text,
        option_a,
        option_b,
        option_c,
        option_d,
        correct_option
    ):

        self.document_id = document_id

        self.question_text = question_text

        self.option_a = option_a

        self.option_b = option_b

        self.option_c = option_c

        self.option_d = option_d

        self.correct_option = correct_option

    def to_dict(self):

        return {

            "id":
            self.id,

            "document_id":
            self.document_id,

            "question_text":
            self.question_text,

            "option_a":
            self.option_a,

            "option_b":
            self.option_b,

            "option_c":
            self.option_c,

            "option_d":
            self.option_d,

            "correct_option":
            self.correct_option,

            "difficulty":
            self.difficulty,

            "status":
            self.status,

            "explanation":
            self.explanation,

            "marks":
            self.marks,

            "negative_mark":
            self.negative_mark,

            "topic_name":
            self.topic_name,

            "unit_name":
            self.unit_name,

            "created_at":
            self.created_at

        }

    def __repr__(self):

        return (
            f"<Question "
            f"{self.id}>"
        )