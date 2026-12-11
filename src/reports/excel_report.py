
"""Excel report generation module."""

from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


def generate_excel_report(candidates, output_path):
    """Generate an Excel report from ranked candidates."""

    if not candidates:
        raise ValueError("No candidate data available.")

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Candidate Results"

    headers = [
        "Rank",
        "Resume Name",
        "Semantic Similarity (%)",
        "Skill Coverage (%)",
        "Matching Indicator (%)",
        "Matched Skills",
        "Missing Skills",
        "Review Status",
    ]

    sheet.append(headers)

    for candidate in candidates:
        skills = candidate["skill_analysis"]

        sheet.append([
            candidate["rank"],
            candidate["file_name"],
            candidate["semantic_similarity"],
            skills["skill_coverage"],
            candidate["matching_indicator"],
            ", ".join(skills["matched_skills"]),
            ", ".join(skills["missing_skills"]),
            "Requires Human Review",
        ])

    # Header styling
    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            fill_type="solid",
            fgColor="263B5E"
        )
        cell.alignment = Alignment(
            horizontal="center",
            vertical="center"
        )

    # Automatic column widths
    for column in sheet.columns:
        max_length = max(
            len(str(cell.value or ""))
            for cell in column
        )

        column_letter = get_column_letter(column[0].column)

        sheet.column_dimensions[column_letter].width = min(
            max_length + 3,
            45
        )

    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    workbook.save(output_path)

    return output_path
