# AI Resume Screening System

An AI-assisted resume screening and candidate ranking application built with Python and Streamlit. It analyzes resumes against job descriptions, compares skills, calculates semantic similarity, ranks candidates, and generates downloadable reports.

## Overview

The AI Resume Screening System helps users organize and analyze multiple resumes efficiently. It extracts information from PDF and DOCX files, identifies relevant skills, compares resume content with job requirements, and provides an experimental matching indicator to support human review.

## Features

- Upload multiple PDF and DOCX resumes.
- Extract text from PDF and DOCX files.
- OCR support for scanned PDF pages.
- Validate file formats and file sizes.
- Extract technical and professional skills.
- Analyze job descriptions and required skills.
- Calculate semantic similarity using Sentence-BERT.
- Compare required and matched skills.
- Calculate configurable candidate matching indicators.
- Rank candidates based on matching results.
- Shortlist candidates using a configurable threshold.
- Generate downloadable Excel and PDF reports.
- Display explainable matching results through a Streamlit dashboard.

## Technology Stack

- **Language:** Python
- **Frontend:** Streamlit
- **NLP / Embeddings:** Sentence-Transformers (Sentence-BERT)
- **Machine Learning:** Scikit-learn
- **PDF Processing:** PyMuPDF
- **DOCX Processing:** python-docx
- **OCR:** Tesseract OCR, Pytesseract, Pillow
- **Excel Reports:** OpenPyXL
- **PDF Reports:** ReportLab
- **Testing:** Pytest

## How Candidate Matching Works

The system evaluates resumes using two main components:

1. **Semantic Similarity:** Measures how closely the resume content relates to the job description using Sentence-BERT.
2. **Skill Coverage:** Measures how many required skills are found in the resume.

These components are combined using configurable weights to calculate an experimental matching indicator. Candidates are then ranked and can be shortlisted using a selected threshold.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/adr509452-sys/ai-resume-screening.git
cd ai-resume-screening
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Linux / Kali Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install streamlit pymupdf python-docx sentence-transformers scikit-learn pytesseract pillow openpyxl reportlab pytest
```

For OCR support on Debian-based Linux systems:

```bash
sudo apt install tesseract-ocr
```

### 4. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## Run Tests

Run the unit test suite:

```bash
python -m pytest -v
```

Check Python syntax:

```bash
python -m compileall -q src app.py tests
```

## Project Structure

```text
ai-resume-screening/
│
├── app.py
├── src/
│   ├── embeddings/
│   ├── extraction/
│   ├── matching/
│   ├── nlp/
│   ├── pipeline/
│   ├── preprocessing/
│   ├── ranking/
│   ├── reports/
│   └── utils/
│
├── tests/
├── config/
├── data/
├── docs/
├── logs/
├── scripts/
├── .gitignore
└── README.md
```

## Important Limitations and Responsible Use

- The matching indicator is experimental and is not a validated prediction of job performance or hiring success.
- Skill extraction currently relies on a predefined skill dictionary and matching rules.
- OCR results may contain errors depending on document quality.
- The system is designed to support human decision-making, not replace it.
- Protected characteristics and their proxies should not be used for candidate scoring.
- All candidate evaluations and hiring decisions should be reviewed by a qualified human.

## Project Status

Core application features implemented. Unit testing and final improvements are in progress.

## Future Improvements

- Improve skill extraction and NLP capabilities.
- Add more comprehensive resume analysis.
- Improve OCR accuracy and document handling.
- Expand automated testing.
- Improve dashboard usability and reporting.

## License

This project is currently under development. A license may be added before public release.
