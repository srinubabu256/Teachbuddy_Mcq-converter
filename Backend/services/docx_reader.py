from docx import Document

class DocxReader:

    @staticmethod
    def read_docx(file_path):

        try:

            doc = Document(file_path)

            lines = []

            for paragraph in doc.paragraphs:

                text = paragraph.text.strip()

                if text:

                    lines.append(text)

            return lines

        except Exception as e:

            print(
                f"Error Reading DOCX: {e}"
            )

            return []

    @staticmethod
    def read_with_line_numbers(
        file_path
    ):

        try:

            doc = Document(file_path)

            data = []

            count = 1

            for paragraph in doc.paragraphs:

                text = paragraph.text.strip()

                if text:

                    data.append({

                        "line_no":
                        count,

                        "text":
                        text

                    })

                    count += 1

            return data

        except Exception as e:

            print(
                f"Error Reading DOCX: {e}"
            )

            return []

    @staticmethod
    def get_total_lines(
        file_path
    ):

        try:

            doc = Document(file_path)

            total = 0

            for paragraph in doc.paragraphs:

                text = paragraph.text.strip()

                if text:

                    total += 1

            return total

        except Exception:

            return 0

    @staticmethod
    def get_document_info(
        file_path
    ):

        try:

            doc = Document(file_path)

            properties = (
                doc.core_properties
            )

            return {

                "author":
                properties.author,

                "title":
                properties.title,

                "subject":
                properties.subject,

                "created":
                properties.created,

                "modified":
                properties.modified

            }

        except Exception as e:

            print(
                f"Error: {e}"
            )

            return {}

    @staticmethod
    def extract_tables(
        file_path
    ):

        try:

            doc = Document(file_path)

            tables_data = []

            for table in doc.tables:

                table_rows = []

                for row in table.rows:

                    row_data = []

                    for cell in row.cells:

                        row_data.append(
                            cell.text.strip()
                        )

                    table_rows.append(
                        row_data
                    )

                tables_data.append(
                    table_rows
                )

            return tables_data

        except Exception as e:

            print(
                f"Error: {e}"
            )

            return []

    @staticmethod
    def read_complete_document(
        file_path
    ):

        result = {

            "lines": [],

            "tables": [],

            "info": {}

        }

        result["lines"] = (
            DocxReader.read_docx(
                file_path
            )
        )

        result["tables"] = (
            DocxReader.extract_tables(
                file_path
            )
        )

        result["info"] = (
            DocxReader.get_document_info(
                file_path
            )
        )

        return result