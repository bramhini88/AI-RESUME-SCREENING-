from PyPDF2 import PdfReader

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
        return 0.0

    common_words = resume_words.intersection(jd_words)
    score = round((len(common_words) / len(jd_words)) * 100, 2)
    return min(score, 100.0)

def screen_resume(uploaded_file, job_description):
    resume_text = extract_text_from_pdf(uploaded_file)
    if not resume_text:
        return {
            "status": "error",
            "message": "No text found in PDF"
        }

    score = calculate_match_score(resume_text, job_description)

    return {
        "status": "success",
        "resume_text": resume_text,
        "score": score
    }