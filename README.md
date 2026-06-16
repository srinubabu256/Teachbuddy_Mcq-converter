# Srinubabu MCQ Document to Excel Converter

## 🚀 Overview
The **MCQ Document to Excel Converter** is an automated web application designed to drastically reduce the time spent on manual data entry. It takes Word documents (`.docx`) containing Multiple Choice Questions (MCQs) prepared by trainers, parses the content, and automatically converts them into a structured Excel (`.xlsx`) format. 

What usually takes 30-60 minutes of manual copy-pasting is reduced to a 5-10 second automated workflow.

## ✨ Features
*   **User Authentication:** Secure login and session management for users.
*   **Analytics Dashboard:** Quick overview of total documents processed, questions extracted, and files exported.
*   **Smart Document Parsing:** Automatically reads uploaded `.docx` files and extracts the Question text, Options (A, B, C, D), and the Correct Answer.
*   **Interactive Preview:** Review parsed questions in a web UI before generating the Excel file. Allows for quick edits or deletions of improperly formatted questions.
*   **Instant Excel Generation:** One-click generation of `.xlsx` files with clean columns (Question, A, B, C, D, Answer).
*   **Export History:** Keeps a database record of all uploaded documents and generated files.

## 🛠️ Tech Stack
*   **Backend:** Python, Flask (Web Framework)
*   **Database:** Relational DB (SQLite/MySQL/PostgreSQL) with ORM (e.g., SQLAlchemy)
*   **Document Processing:** `python-docx` (for reading Word files)
*   **Excel Processing:** `pandas` or `openpyxl` (for generating Excel files)
*   **Frontend:** HTML5, CSS3, JavaScript (Jinja2 Templates)

## 📁 Folder Structure
```text
Backend/
├── models/               # Database schemas and models
│   ├── user.py
│   ├── document.py
│   ├── question.py
│   └── export.py
├── routes/               # URL routing and controller logic
│   ├── auth.py
│   ├── dashboard.py
│   ├── upload.py
│   └── export.py
├── services/             # Core business logic
│   ├── docx_reader.py    # Extracts raw text from .docx
│   ├── mcq_parser.py     # Parses raw text into structured JSON/Objects
│   └── excel_generator.py# Converts structured data into .xlsx
├── templates/            # HTML views (Jinja2)
│   ├── login.html
│   ├── dashboard.html
│   ├── upload.html
│   ├── preview.html
│   ├── history.html
│   └── settings.html
└── static/               # Frontend assets
    ├── css/
    └── js/
```

## 🗄️ Database Schema
The application relies on four primary tables:
1.  **`users`**: Stores `id`, `username`, `email`, `password` (hashed), `role`.
2.  **`documents`**: Stores `id`, `file_name`, `upload_date`, `total_questions`.
3.  **`questions`**: Stores `id`, `document_id` (Foreign Key), `question_text`, `option_a`, `option_b`, `option_c`, `option_d`, `correct_option`.
4.  **`exports`**: Stores `id`, `document_id` (Foreign Key), `excel_file_name`, `generated_date`.

## ⚙️ Installation & Setup (Local Development)

1. **Clone the repository** (if applicable)
2. **Create a Virtual Environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```
3. **Install Dependencies:**
   Ensure you have a `requirements.txt` file, then run:
   ```bash
   pip install -r requirements.txt
   ```
4. **Initialize the Database:**
   ```bash
   python -c "from app import db; db.create_all()"
   ```
5. **Run the Application:**
   ```bash
   python app.py
   # OR using flask run
   flask run --host=0.0.0.0 --port=5000
   ```
6. **Access the App:** Open your browser and navigate to `http://localhost:5000`

## ⚠️ Known Limitations & Future Improvements
*   **Strict Parsing Format:** Currently, the `MCQParser` expects documents to follow a very specific format (e.g., `1. Question`, `A. Option`). If trainers use varying formats (like `Q1)`, `a)`, `Ans:`), the parser may miss data. 
*   **Upcoming Fix:** The next major update will introduce robust Regular Expressions (Regex) in `mcq_parser.py` to intelligently identify various question/option patterns regardless of minor formatting inconsistencies.
