import os
import pandas as pd

class ExcelGenerator:

    @staticmethod
    def generate_excel(
        questions,
        output_path
    ):

        try:
            from openpyxl.styles import PatternFill
            import re

            rows = []

            for index, q in enumerate(
                questions,
                start=1
            ):
                
                question_text = q.get("question_text", "")
                if not re.match(r"^\d+[\.\)]", question_text):
                    question_text = f"{index}. {question_text}"

                row = {
                    "questionText": question_text,
                    "difficulty": q.get("difficulty", ""),
                    "status": q.get("status", ""),
                    "explanation": q.get("explanation", ""),
                    "marks": q.get("marks", ""),
                    "negativeMark": q.get("negative_mark", ""),
                    "topicName": q.get("topic_name", ""),
                    "unitName": q.get("unit_name", ""),
                    "optionA": q.get("option_a", ""),
                    "optionB": q.get("option_b", ""),
                    "optionC": q.get("option_c", ""),
                    "optionD": q.get("option_d", ""),
                    "optionE": "",
                    "optionF": "",
                    "correctOption": q.get("correct_option", "")
                }

                rows.append(row)

            df = pd.DataFrame(rows)

            output_dir = os.path.dirname(
                output_path
            )

            os.makedirs(
                output_dir,
                exist_ok=True
            )

            with pd.ExcelWriter(
                output_path,
                engine="openpyxl"
            ) as writer:

                df.to_excel(
                    writer,
                    index=False,
                    sheet_name="MCQ Questions"
                )

                worksheet = (
                    writer.sheets[
                        "MCQ Questions"
                    ]
                )
                
                lime_fill = PatternFill(start_color="CCFF00", end_color="CCFF00", fill_type="solid")
                for cell in worksheet[1]:
                    cell.fill = lime_fill

                worksheet.column_dimensions["A"].width = 50
                worksheet.column_dimensions["B"].width = 15
                worksheet.column_dimensions["C"].width = 15
                worksheet.column_dimensions["D"].width = 25
                worksheet.column_dimensions["E"].width = 10
                worksheet.column_dimensions["F"].width = 15
                worksheet.column_dimensions["G"].width = 20
                worksheet.column_dimensions["H"].width = 15
                worksheet.column_dimensions["I"].width = 30
                worksheet.column_dimensions["J"].width = 30
                worksheet.column_dimensions["K"].width = 30
                worksheet.column_dimensions["L"].width = 30
                worksheet.column_dimensions["M"].width = 15
                worksheet.column_dimensions["N"].width = 15
                worksheet.column_dimensions["O"].width = 15

            return {

                "success": True,

                "message":
                "Excel Generated Successfully",

                "file_path":
                output_path

            }

        except Exception as e:

            return {

                "success": False,

                "message":
                str(e)

            }

    @staticmethod
    def generate_empty_template(
        output_path
    ):
        try:
            from openpyxl.styles import PatternFill
            columns = [
                "questionText",
                "difficulty",
                "status",
                "explanation",
                "marks",
                "negativeMark",
                "topicName",
                "unitName",
                "optionA",
                "optionB",
                "optionC",
                "optionD",
                "optionE",
                "optionF",
                "correctOption"
            ]
    
            df = pd.DataFrame(columns=columns)
            
            with pd.ExcelWriter(
                output_path,
                engine="openpyxl"
            ) as writer:
    
                df.to_excel(
                    writer,
                    index=False,
                    sheet_name="Template"
                )
    
                worksheet = writer.sheets["Template"]
                lime_fill = PatternFill(start_color="CCFF00", end_color="CCFF00", fill_type="solid")
                for cell in worksheet[1]:
                    cell.fill = lime_fill
                    
                worksheet.column_dimensions["A"].width = 50
                worksheet.column_dimensions["B"].width = 15
                worksheet.column_dimensions["C"].width = 15
                worksheet.column_dimensions["D"].width = 25
                worksheet.column_dimensions["E"].width = 10
                worksheet.column_dimensions["F"].width = 15
                worksheet.column_dimensions["G"].width = 20
                worksheet.column_dimensions["H"].width = 15
                worksheet.column_dimensions["I"].width = 30
                worksheet.column_dimensions["J"].width = 30
                worksheet.column_dimensions["K"].width = 30
                worksheet.column_dimensions["L"].width = 30
                worksheet.column_dimensions["M"].width = 15
                worksheet.column_dimensions["N"].width = 15
                worksheet.column_dimensions["O"].width = 15
    
            return output_path
        except Exception as e:
            print("Error generating template:", e)
            return output_path

    @staticmethod
    def get_total_questions(
        excel_path
    ):

        try:

            df = pd.read_excel(
                excel_path
            )

            return len(df)

        except Exception:

            return 0