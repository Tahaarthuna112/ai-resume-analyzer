import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Resume Analyzer", layout="centered")

st.title("🧠 AI Resume Analyzer")
st.write("Upload your resume and paste a job description to see the match.")

with st.form("analyze_form"):
    resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
    job_description = st.text_area("Job Description", height=200)
    submitted = st.form_submit_button("Analyze")

if submitted:
    if not resume_file or not job_description.strip():
        st.warning("Please upload a resume and provide a job description.")
    else:
        with st.spinner("Analyzing..."):
            files = {
                "resume": (resume_file.name, resume_file, "application/pdf")
            }
            params = {
                "job_description": job_description
            }

            try:
                response = requests.post(
                    f"{API_URL}/resume/analyze",
                    files=files,
                    params=params,
                    timeout=60
                )
                response.raise_for_status()
                data = response.json()

                st.success("Analysis Complete")

                st.metric("Match Score (%)", data["match_score"])

                col1, col2 = st.columns(2)
                with col1:
                    st.subheader("Matched Skills")
                    if data["matched_skills"]:
                        for s in data["matched_skills"]:
                            st.write(f"✅ {s}")
                    else:
                        st.write("No matched skills found.")

                with col2:
                    st.subheader("Missing Skills")
                    if data["missing_skills"]:
                        for s in data["missing_skills"]:
                            st.write(f"❌ {s}")
                    else:
                        st.write("No missing skills.")

            except requests.exceptions.RequestException as e:
                st.error(f"API Error: {e}")
