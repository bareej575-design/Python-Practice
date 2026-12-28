from __future__ import annotations

import pandas as pd
import streamlit as st

from skillgap.core import (
    GapAnalysis,
    analyze_gap,
    build_pdf_report,
    extract_resume_text,
)

MAX_UPLOAD_BYTES = 10 * 1024 * 1024

st.set_page_config(
    page_title="CV skills gap analyzer",
    page_icon=":material/assignment:",
    layout="wide",
)

st.title("CV skills gap analyzer", icon=":material/assignment:")
st.caption(
    "Compare a CV with a job description and get a clear, downloadable skills-gap report."
)
st.info(
    "Your uploaded CV is processed in memory for this analysis. "
    "The app does not save or send it to an external service."
)

with st.form("gap_analysis_form"):
    uploaded_cv = st.file_uploader(
        "Upload a CV",
        type=["pdf", "docx", "txt"],
        help="Supported formats: text-based PDF, DOCX, and plain text. Maximum size: 10 MB.",
    )
    job_description = st.text_area(
        "Paste the job description",
        height=220,
        placeholder="Paste the responsibilities and requirements from the job posting.",
    )
    additional_skills = st.text_input(
        "Additional required skills (optional)",
        placeholder="Comma-separated, e.g. stakeholder management, Figma",
        help="Add important skills that may not be in the built-in technology vocabulary.",
    )
    submitted = st.form_submit_button(
        "Analyze skills gap",
        type="primary",
        width="stretch",
    )

if submitted:
    st.session_state.pop("gap_analysis", None)
    st.session_state.pop("cv_filename", None)

    if uploaded_cv is None:
        st.error("Upload a CV before starting the analysis.")
    elif uploaded_cv.size > MAX_UPLOAD_BYTES:
        st.error("The CV is larger than 10 MB. Upload a smaller file.")
    elif not job_description.strip():
        st.error("Paste a job description before starting the analysis.")
    else:
        try:
            resume_text = extract_resume_text(uploaded_cv.name, uploaded_cv.getvalue())
            st.session_state["gap_analysis"] = analyze_gap(
                resume_text,
                job_description,
                additional_skills,
            )
            st.session_state["cv_filename"] = uploaded_cv.name
        except ValueError as exc:
            st.error(str(exc))

analysis: GapAnalysis | None = st.session_state.get("gap_analysis")
if analysis is not None:
    st.header("Your skills gap report")
    st.caption(
        f"Compared with {st.session_state.get('cv_filename', 'the uploaded CV')}. "
        "This checks whether skills are mentioned; it does not measure proficiency."
    )

    if not analysis.required_skills:
        st.warning(
            "No skills were recognized in the job description. Add skills in "
            "'Additional required skills' and submit the analysis again."
        )
    else:
        with st.container(horizontal=True):
            st.metric(
                "Required skills matched",
                f"{len(analysis.matched_skills)} / {len(analysis.required_skills)}",
                border=True,
            )
            st.metric(
                "Skills coverage",
                f"{analysis.match_percent:.0f}%",
                border=True,
            )

        st.progress(
            analysis.match_percent / 100,
            text="Share of recognized job skills also mentioned in the CV",
        )

        chart_data = pd.DataFrame(
            {
                "Status": ["Matched", "Missing"],
                "Skills": [
                    len(analysis.matched_skills),
                    len(analysis.missing_skills),
                ],
            }
        )
        st.echarts_chart(
            {
                "tooltip": {"trigger": "axis"},
                "dataset": {"source": chart_data},
                "xAxis": {"type": "value", "min": 0},
                "yAxis": {"type": "category"},
                "series": [
                    {
                        "type": "bar",
                        "encode": {"x": "Skills", "y": "Status"},
                        "label": {"show": True, "position": "right"},
                    }
                ],
            },
            alt=(
                f"{len(analysis.matched_skills)} required skills matched and "
                f"{len(analysis.missing_skills)} not found in the CV"
            ),
        )

        matched_column, missing_column = st.columns(2)
        with matched_column:
            st.subheader("Skills found in both")
            if analysis.matched_skills:
                st.dataframe(
                    pd.DataFrame({"Skill": analysis.matched_skills}),
                    hide_index=True,
                    alt="Required skills that are mentioned in both the CV and job description",
                )
            else:
                st.caption("No required skills were found in the CV.")

        with missing_column:
            st.subheader("Potential skills gaps")
            if analysis.missing_skills:
                st.dataframe(
                    pd.DataFrame({"Skill": analysis.missing_skills}),
                    hide_index=True,
                    alt="Required skills not found in the CV",
                )
            else:
                st.success("All recognized required skills were found in the CV.")

    st.download_button(
        "Download PDF report",
        data=build_pdf_report(analysis),
        file_name="cv-skills-gap-report.pdf",
        mime="application/pdf",
        icon=":material/download:",
    )
