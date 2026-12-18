"""AI Resume Screening System - Streamlit Dashboard."""

import streamlit as st
import tempfile
from pathlib import Path

from src.pipeline.resume_pipeline import process_resume
from src.matching.combined_matcher import CombinedMatcher
from src.ranking.candidate_ranker import rank_candidates
from src.ranking.shortlister import shortlist_candidates
from src.reports.excel_report import generate_excel_report
from src.reports.pdf_report import generate_pdf_report


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)


# --------------------------------------------------
# LOAD AI MODEL
# --------------------------------------------------

@st.cache_resource
def load_matcher():
    """Load the semantic model once and reuse it."""
    return CombinedMatcher()


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("📄 AI Resume Screening System")

st.caption(
    "AI-assisted resume analysis and candidate matching"
)

st.divider()


# --------------------------------------------------
# SIDEBAR SETTINGS
# --------------------------------------------------

st.sidebar.title("Screening Settings")

threshold = st.sidebar.slider(
    "Shortlisting Threshold (%)",
    min_value=0,
    max_value=100,
    value=40
)

st.sidebar.info(
    "Matching indicators are experimental. "
    "All candidate decisions require human review."
)


# --------------------------------------------------
# JOB DESCRIPTION INPUT
# --------------------------------------------------

st.subheader("1. Job Description")

job_description = st.text_area(
    "Enter the Job Description",
    height=200,
    placeholder="Paste the job description here..."
)


# --------------------------------------------------
# RESUME UPLOAD
# --------------------------------------------------

st.subheader("2. Upload Resumes")

uploaded_files = st.file_uploader(
    "Upload PDF or DOCX resumes",
    type=["pdf", "docx"],
    accept_multiple_files=True
)


# --------------------------------------------------
# ANALYZE RESUMES
# --------------------------------------------------

if st.button("🔍 Analyze Resumes", type="primary"):

    if not job_description.strip():

        st.error("Please enter a job description.")

    elif not uploaded_files:

        st.error("Please upload at least one resume.")

    else:

        matcher = load_matcher()

        candidates = []
        errors = []

        progress = st.progress(0)

        for index, uploaded_file in enumerate(uploaded_files):

            temp_path = None

            try:

                suffix = Path(uploaded_file.name).suffix.lower()

                with tempfile.NamedTemporaryFile(
                    suffix=suffix,
                    delete=False
                ) as temp_file:

                    temp_path = Path(temp_file.name)
                    temp_file.write(uploaded_file.getvalue())

                # Extract resume information
                resume = process_resume(temp_path)

                # Analyze resume
                analysis = matcher.analyze(
                    resume["resume_text"],
                    resume["skills"],
                    job_description
                )

                # Store candidate results
                candidates.append({
                    "file_name": uploaded_file.name,
                    "semantic_similarity": analysis[
                        "semantic_similarity"
                    ],
                    "skill_analysis": analysis[
                        "skill_analysis"
                    ],
                })

            except Exception as error:

                errors.append(
                    f"{uploaded_file.name}: {error}"
                )

            finally:
                if temp_path is not None:
                    try:
                        temp_path.unlink(missing_ok=True)
                    except OSError as cleanup_error:
                        errors.append(
                            f"{uploaded_file.name}: "
                            f"Temporary file cleanup failed: {cleanup_error}"
                        )

                progress.progress(
                    (index + 1) / len(uploaded_files)
                )

        # Display processing errors
        if errors:

            with st.expander("Files with errors"):

                for error in errors:
                    st.error(error)

        # Rank and shortlist candidates
        if candidates:

            ranked = rank_candidates(candidates)

            shortlist = shortlist_candidates(
                ranked,
                threshold=threshold
            )

            st.session_state["ranked_candidates"] = ranked
            st.session_state["shortlist"] = shortlist

            st.success("Resume analysis completed!")

        else:

            st.error("No resumes could be processed.")


# --------------------------------------------------
# SCREENING RESULTS
# --------------------------------------------------

if "ranked_candidates" in st.session_state:

    ranked = st.session_state["ranked_candidates"]

    # Recalculate shortlisting using current threshold
    shortlist = shortlist_candidates(
        ranked,
        threshold=threshold
    )

    st.session_state["shortlist"] = shortlist

    st.divider()

    st.subheader("3. Screening Results")


    # --------------------------------------------------
    # SUMMARY METRICS
    # --------------------------------------------------

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Candidates",
        len(ranked)
    )

    col2.metric(
        "Shortlisted",
        shortlist["total_shortlisted"]
    )

    col3.metric(
        "Not Shortlisted",
        shortlist["total_not_shortlisted"]
    )


    # --------------------------------------------------
    # CANDIDATE RANKING TABLE
    # --------------------------------------------------

    st.subheader("Candidate Ranking")

    table_data = []

    for candidate in ranked:

        table_data.append({

            "Rank": candidate["rank"],

            "Resume": candidate["file_name"],

            "Semantic Similarity (%)":
                candidate["semantic_similarity"],

            "Skill Coverage (%)":
                candidate["skill_analysis"]["skill_coverage"],

            "Matching Indicator (%)":
                candidate["matching_indicator"],

        })

    st.dataframe(
        table_data,
        width="stretch",
        hide_index=True
    )


    # --------------------------------------------------
    # CANDIDATE DETAILS
    # --------------------------------------------------

    st.subheader("4. Candidate Details")

    for candidate in ranked:

        with st.expander(
            f"Rank {candidate['rank']} - {candidate['file_name']}"
        ):

            st.write(
                "Semantic Similarity:",
                f"{candidate['semantic_similarity']}%"
            )

            st.write(
                "Skill Coverage:",
                f"{candidate['skill_analysis']['skill_coverage']}%"
            )

            st.write(
                "Matching Indicator:",
                f"{candidate['matching_indicator']}%"
            )

            st.write(
                "Matched Skills:",
                ", ".join(
                    candidate["skill_analysis"]["matched_skills"]
                ) or "None"
            )

            st.write(
                "Missing Skills:",
                ", ".join(
                    candidate["skill_analysis"]["missing_skills"]
                ) or "None"
            )


    # --------------------------------------------------
    # REPORT GENERATION AND DOWNLOAD
    # --------------------------------------------------

    st.divider()

    st.subheader("5. Download Screening Reports")

    export_directory = Path("data/exports")
    export_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    excel_path = (
        export_directory / "candidate_report.xlsx"
    )

    pdf_path = (
        export_directory / "candidate_report.pdf"
    )

    try:

        # Generate Excel report
        generate_excel_report(
            ranked,
            excel_path
        )

        # Generate PDF report
        generate_pdf_report(
            ranked,
            pdf_path
        )

        # Read report files
        excel_data = excel_path.read_bytes()
        pdf_data = pdf_path.read_bytes()

        col1, col2 = st.columns(2)

        with col1:

            st.download_button(
                label="📊 Download Excel Report",
                data=excel_data,
                file_name="candidate_report.xlsx",
                mime=(
                    "application/vnd.openxmlformats-officedocument."
                    "spreadsheetml.sheet"
                ),
                width="stretch"
            )

        with col2:

            st.download_button(
                label="📄 Download PDF Report",
                data=pdf_data,
                file_name="candidate_report.pdf",
                mime="application/pdf",
                width="stretch"
            )

        st.success(
            "Excel and PDF reports are ready to download."
        )

    except Exception as error:

        st.error(
            f"Report generation failed: {error}"
        )


    # --------------------------------------------------
    # HUMAN REVIEW DISCLAIMER
    # --------------------------------------------------

    st.info(
        "These results support human review only. "
        "They are not validated predictions of job performance "
        "or automatic hiring decisions."
    )
