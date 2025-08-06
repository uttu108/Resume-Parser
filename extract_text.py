import os
import re
from pdfminer.high_level import extract_text as extract_pdf_text
import docx


SKILLS = [
    "python", "java", "c++", "machine learning", "deep learning", "nlp",
    "computer vision", "data science", "sql", "mysql", "postgresql",
    "excel", "pandas", "numpy", "matplotlib", "tensorflow", "keras",
    "scikit-learn", "flask", "django", "html", "css", "javascript",
    "git", "linux", "power bi", "tableau", "spark"
]

EDUCATION_KEYWORDS = [
    "b.tech", "btech", "bachelor", "m.tech", "mtech", "master",
    "b.sc", "bsc", "m.sc", "msc", "bca", "mca", "ph.d", "mba", "college", "university"
]

EXPERIENCE_KEYWORDS = [
    "intern", "internship", "experience", "developer", "engineer", "manager", "company",
    "work", "project", "freelancer", "employee", "trainee"
]

# ====== Text Extraction ======
def extract_text_from_pdf(pdf_path):
    try:
        text = extract_pdf_text(pdf_path)
        return text
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return ""

def extract_text_from_docx(docx_path):
    try:
        doc = docx.Document(docx_path)
        text = "\n".join([para.text for para in doc.paragraphs])
        return text
    except Exception as e:
        print(f"Error reading DOCX: {e}")
        return ""

def extract_resume_text(file_path):
    if file_path.endswith(".pdf"):
        return extract_text_from_pdf(file_path)
    elif file_path.endswith(".docx"):
        return extract_text_from_docx(file_path)
    else:
        print("Unsupported file format. Please use PDF or DOCX.")
        return ""

# ====== Info Extraction ======
def extract_email(text):
    email = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)
    return email[0] if email else None

def extract_phone(text):
    phone = re.findall(r"\+?\d[\d\s\-]{8,}\d", text)
    return phone[0] if phone else None

def extract_name(text):
    lines = text.strip().split("\n")
    for line in lines:
        if line.strip():
            return line.strip()
    return None

def extract_skills(text, skills_list):
    text = text.lower()
    extracted = []
    for skill in skills_list:
        if skill.lower() in text:
            extracted.append(skill)
    return extracted

def extract_education(text, edu_keywords):
    lines = text.lower().split("\n")
    education_lines = [line.strip() for line in lines if any(keyword in line for keyword in edu_keywords)]
    return education_lines

def extract_experience(text, exp_keywords):
    lines = text.lower().split("\n")
    experience_lines = [line.strip() for line in lines if any(keyword in line for keyword in exp_keywords)]
    return experience_lines

def parse_resume(file_path):
    text = extract_resume_text(file_path)

    parsed_data = {
        "Name": extract_name(text),
        "Email": extract_email(text),
        "Phone": extract_phone(text),
        "Skills": extract_skills(text, SKILLS),
        "Education": extract_education(text, EDUCATION_KEYWORDS),
        "Experience": extract_experience(text, EXPERIENCE_KEYWORDS)
    }

    return parsed_data


# ====== Test the functions ======
if __name__ == "__main__":
    path = "resumes/Uttam_Thummar_Resume.pdf"  # Change if needed
    data = parse_resume(path)

    print("\n----- Parsed Resume Data -----\n")
    for key, value in data.items():
        if isinstance(value, list):
            print(f"{key}:")
            for item in value:
                print(" -", item)
        else:
            print(f"{key}: {value}")

