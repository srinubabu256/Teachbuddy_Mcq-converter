from app import db
from datetime import datetime

class User(db.Model):

    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    email = db.Column(
        db.String(150),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )

    role = db.Column(
        db.String(50),
        default="ADMIN"
    )

    status = db.Column(
        db.String(20),
        default="ACTIVE"
    )

    mobile_number = db.Column(
        db.String(20)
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

    documents = db.relationship(
        "Document",
        backref="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __init__(
        self,
        username,
        email,
        password,
        role="ADMIN"
    ):

        self.username = username

        self.email = email

        self.password = password

        self.role = role

    def is_admin(self):

        return self.role == "ADMIN"

    def is_active(self):

        return self.status == "ACTIVE"

    def to_dict(self):

        return {

            "id":
            self.id,

            "username":
            self.username,

            "email":
            self.email,

            "role":
            self.role,

            "status":
            self.status,

            "mobile_number":
            self.mobile_number,

            "created_at":
            self.created_at

        }

    def __repr__(self):

        return (
            f"<User "
            f"{self.username}>"
        )