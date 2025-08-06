import os
import re
import pdfplumber
import docx2txt

def extract_text(file_path):
    # your code here...

    text = ""
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    elif ext == ".docx":
        text = docx2txt.process(file_path)
    elif ext == ".txt":
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
    else:
        raise ValueError("Unsupported file format")

    return text.strip()

def extract_email(text):
    matches = re.findall(r'\b[\w\.-]+@[\w\.-]+\.\w{2,}\b', text)
    return matches[0] if matches else "Not found"

def extract_phone(text):
    pattern = r'(\+?\d[\d\s\-\(\)]{8,})'
    matches = re.finditer(pattern, text)

    valid_numbers = []
    seen = set()

    for match in matches:
        raw_number = match.group().strip()
        digits_only = re.sub(r'\D', '', raw_number)
        if 10 <= len(digits_only) <= 15 and digits_only not in seen:
            seen.add(digits_only)
            valid_numbers.append(raw_number)

    return ", ".join(valid_numbers) if valid_numbers else "Not found"

def extract_name(text):
    lines = text.split('\n')
    lines = [line.strip() for line in lines if line.strip()]
    ignore_keywords = ['resume', 'curriculum', 'email', 'phone', '@', 'experience', 'education', 'skills']

    for line in lines:
        words = line.split()
        if 2 <= len(words) <= 4 and all(word[0].isupper() for word in words if word.isalpha()):
            if not any(keyword in line.lower() for keyword in ignore_keywords):
                return line
    return "Not found"

def extract_skills(text):
    skills_list = [
        "python", "java", "c++", "c#", "sql", "machine learning", "deep learning", "analytics",
        "excel", "docker", "html", "css", "javascript", "time management", "problem solving", "linux",
        "public relation", "digital marketing", "effective communication", "project management", "leadership",
        "teamwork", "flask", "critical thinking", "fast learning", "effective learning"
    ]
    text_lower = text.lower()
    found = []

    for skill in skills_list:
        if re.search(r'\b' + re.escape(skill) + r'\b', text_lower):
            found.append(skill)

    return ", ".join(found) if found else "No skills found"
