import os

class Config:

    SECRET_KEY = "mcq_converter_secret_key"

    SQLALCHEMY_DATABASE_URI = (
        "mysql+pymysql://root:root@localhost/mcq_converter"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = "uploads"

    OUTPUT_FOLDER = "outputs"

    MAX_CONTENT_LENGTH = 20 * 1024 * 1024

    ALLOWED_EXTENSIONS = {

        "docx",

        "pdf"

    }