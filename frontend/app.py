import streamlit as st
from PyPDF2 import PdfReader

st.set_page_config(page_title="AI Resume Screening", page_icon="📄", layout="wide")

def extract_text_from_pdf(uploaded_file):
    text = ""
    pdf_reader = PdfReader(uploaded_file)
    for page in pdf_reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text.strip()

def calculate_match_score(resume_text, jd_text):
    resume_words = set(resume_text.lower().split())
    jd_words = set(jd_text.lower().split())

    if not jd_words:
        return 0

    common_words = resume_words.intersection(jd_words)
    score = round((len(common_words) / len(jd_words)) * 100, 2)
    return min(score, 100)

st.title("AI Resume Screening")
st.write("Upload a resume PDF and paste the Job Description to get a basic match score.")

col1, col2 = st.columns(2)

with col1:
    uploaded_file = st.file_uploader("Upload Resume PDF", type=["pdf"])

with col2:
    job_description = st.text_area("Paste Job Description", height=250)

if uploaded_file is not None:
    resume_text = extract_text_from_pdf(uploaded_file)

    if not resume_text:
        st.error("No text found in PDF. Please upload a text-based PDF.")
    else:
        st.subheader("Extracted Resume Text")
        st.text_area("Resume Text", value=resume_text, height=300)

        if job_description.strip():
            score = calculate_match_score(resume_text, job_description)

            st.subheader("Screening Result")
            st.metric("Match Score", f"{score}%")

            if score >= 60:
                st.success("Good match")
            elif score >= 35:
                st.warning("Average match")
            else:
                st.error("Low match")

            resume_words = set(resume_text.lower().split())
            jd_words = set(job_description.lower().split())
            matched_keywords = sorted(list(resume_words.intersection(jd_words)))

            st.subheader("Matched Keywords")
            if matched_keywords:
                st.write(", ".join(matched_keywords[:100]))
            else:
                st.write("No common keywords found.")
        else:
            st.info("Paste a Job Description to calculate the score.")
            