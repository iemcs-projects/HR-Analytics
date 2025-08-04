import os
import fitz  # PyMuPDF

def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    return " ".join([page.get_text() for page in doc])

def parse_resumes(state):
    folder = "resumes"
    resumes = []
    for file in os.listdir(folder):
        if file.endswith(".pdf"):
            path = os.path.join(folder, file)
            content = extract_text_from_pdf(path)
            resumes.append({
                "name": file.replace(".pdf", ""),
                "file": path,
                "text": content
            })
    return {"parsed_resumes": resumes}
