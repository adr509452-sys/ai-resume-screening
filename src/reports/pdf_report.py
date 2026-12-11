
"""Professional PDF report generation module."""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


def generate_pdf_report(candidates, output_path):
    """Generate a professional PDF report."""

    if not candidates:
        raise ValueError("No candidate data available.")

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    document = SimpleDocTemplate(
        str(output_path),
        pagesize=landscape(A4),
        rightMargin=0.5 * inch,
        leftMargin=0.5 * inch,
        topMargin=0.45 * inch,
        bottomMargin=0.45 * inch,
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=20,
        leading=24,
        textColor=colors.HexColor("#263B5E"),
        alignment=TA_CENTER,
        spaceAfter=8,
    )

    subtitle_style = ParagraphStyle(
        "ReportSubtitle",
        parent=styles["Normal"],
        fontSize=9,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#555555"),
    )

    header_style = ParagraphStyle(
        "TableHeader",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=7,
        leading=9,
        textColor=colors.white,
    )

    body_style = ParagraphStyle(
        "TableBody",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=7.5,
        leading=10,
        textColor=colors.HexColor("#222222"),
    )

    note_style = ParagraphStyle(
        "ReportNote",
        parent=styles["Italic"],
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#444444"),
    )

    elements = []

    elements.append(
        Paragraph("AI Resume Screening Report", title_style)
    )

    elements.append(
        Paragraph(
            "Experimental matching indicators for human review only.",
            subtitle_style,
        )
    )

    elements.append(Spacer(1, 22))

    headers = [
        "Rank",
        "Resume Name",
        "Semantic Similarity (%)",
        "Skill Coverage (%)",
        "Matching Indicator (%)",
        "Matched Skills",
        "Missing Skills",
    ]

    data = [
        [Paragraph(header, header_style) for header in headers]
    ]

    for candidate in candidates:

        skills = candidate["skill_analysis"]

        data.append([
            Paragraph(str(candidate["rank"]), body_style),

            Paragraph(candidate["file_name"], body_style),

            Paragraph(
                f"{candidate['semantic_similarity']:.2f}",
                body_style
            ),

            Paragraph(
                f"{skills['skill_coverage']:.2f}",
                body_style
            ),

            Paragraph(
                f"{candidate['matching_indicator']:.2f}",
                body_style
            ),

            Paragraph(
                ", ".join(skills["matched_skills"]) or "None",
                body_style
            ),

            Paragraph(
                ", ".join(skills["missing_skills"]) or "None",
                body_style
            ),
        ])

    table = Table(
        data,
        repeatRows=1,
        colWidths=[
            0.50 * inch,
            1.65 * inch,
            1.45 * inch,
            1.35 * inch,
            1.55 * inch,
            2.05 * inch,
            2.05 * inch,
        ],
        hAlign="LEFT",
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#263B5E")),

        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

        ("GRID", (0, 0), (-1, -1),
         0.5, colors.HexColor("#C5CDD8")),

        ("VALIGN", (0, 0), (-1, -1), "TOP"),

        ("ALIGN", (0, 0), (0, -1), "CENTER"),

        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [
            colors.white,
            colors.HexColor("#F0F3F8"),
        ]),

        ("LEFTPADDING", (0, 0), (-1, -1), 7),

        ("RIGHTPADDING", (0, 0), (-1, -1), 7),

        ("TOPPADDING", (0, 0), (-1, -1), 10),

        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
    ]))

    elements.append(table)

    elements.append(Spacer(1, 22))

    elements.append(
        Paragraph(
            "<b>Important:</b> This report is a decision-support aid. "
            "It does not predict job performance or hiring success. "
            "All candidates require human review.",
            note_style,
        )
    )

    document.build(elements)

    return output_path
