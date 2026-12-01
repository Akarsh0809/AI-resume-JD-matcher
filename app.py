
import streamlit as st

from src.resume_parser import extract_resume_text
from src.matcher import (
    analyze_resume,
    calculate_match_score,
    calculate_skill_coverage
)

# Configure the application.
st.set_page_config(
    page_title="AI Resume Matcher",
    page_icon="📄",
    layout="wide"
)

st.title("AI Resume & Job Description Matcher")
st.caption("Evidence-based matching powered by Gemini and semantic retrieval")

# Inform users about external AI processing.
st.info(
    "Privacy notice: Document information is processed "
    "using Gemini. Please use anonymized resumes."
)

# Collect user inputs.
col1, col2 = st.columns(2)

with col1:
    uploaded_resume = st.file_uploader(
        "Upload your resume", type=["pdf"]
    )

with col2:
    job_description = st.text_area(
        "Paste the job description", height=250
    )

consent = st.checkbox(
    "I agree to Gemini processing my document information."
)

# Start the analysis.
if st.button("Analyze Resume", type="primary"):

    if uploaded_resume is None or not job_description.strip():
        st.warning("Please provide both documents.")

    elif not consent:
        st.warning("Please confirm your consent.")

    else:
        try:
            with st.spinner("Analyzing requirements and resume evidence..."):

                # Extract text from the uploaded resume.
                resume_text = extract_resume_text(
                    uploaded_resume.getvalue()
                )

                if not resume_text:
                    st.error("No readable text found in the PDF.")
                    st.stop()

                # Run the complete evidence-based AI pipeline.
                results = analyze_resume(
                    resume_text, job_description
                )

                if not results:
                    st.warning("No job requirements were identified.")
                    st.stop()

                # Calculate both scoring metrics.
                baseline = calculate_match_score(
                    resume_text, job_description
                )

                coverage = calculate_skill_coverage(results)

            # Group results by their evaluation status.
            matched = [
                item for item in results
                if item["status"] == "matched"
            ]

            partial = [
                item for item in results
                if item["status"] == "partial"
            ]

            missing = [
                item for item in results
                if item["status"] == "not_found"
            ]

            st.divider()
            st.header("Analysis Results")

            # Display summary metrics.
            m1, m2, m3, m4, m5 = st.columns(5)

            m1.metric("Text Similarity", f"{baseline}%")
            m2.metric("Skill Coverage", f"{coverage}%")
            m3.metric("Matched", len(matched))
            m4.metric("Partial", len(partial))
            m5.metric("Not Found", len(missing))

            st.progress(coverage / 100)

            # Create separate tabs for each match category.
            tab1, tab2, tab3 = st.tabs([
                "✅ Matched",
                "⚠️ Partial",
                "❌ Not Found"
            ])

            # Display skills, evidence and explanations.
            for tab, items in [
                (tab1, matched),
                (tab2, partial),
                (tab3, missing)
            ]:
                with tab:

                    if not items:
                        st.info("No requirements in this category.")

                    for item in items:

                        with st.expander(
                            f"{item['skill']} — "
                            f"{item['priority'].title()}"
                        ):
                            st.write("**Evaluation:**")
                            st.write(item["reason"])

                            if item["evidence"]:
                                st.write("**Resume Evidence:**")
                                st.info(item["evidence"])
                            else:
                                st.caption(
                                    "No verified supporting evidence."
                                )

            # Explain the scoring methodology.
            with st.expander("How are scores calculated?"):
                st.write("Required skills: 2 points")
                st.write("Preferred skills: 1 point")
                st.write("Partial matches: 50% credit")
                st.write("Not found: 0 points")

                st.caption(
                    "Scores are estimates based on extracted "
                    "requirements and retrieved evidence, "
                    "not official ATS scores."
                )

        except Exception as error:
            st.error("Analysis failed. Please try again.")
            st.caption(f"Error type: {type(error).__name__}")
