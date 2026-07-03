import PyPDF2
import docx
import pdfplumber
import os

from parser.extractor import extract_email, extract_phone, extract_skills, extract_name

class ResumeParser:
    def __init__(self, filepath):
        self.filepath = filepath
        self.text = ""
        self.parsed_data = {
            "name": "",
            "email": "",
            "phone": "",
            "skills": [],
            "education": [],
            "projects": [],
            "experience": [],
            "certifications": [],
            "raw_text": ""
        }

    def extract_text(self):
        ext = os.path.splitext(self.filepath)[1].lower()
        if ext == '.pdf':
            self.text = self._extract_from_pdf()
        elif ext == '.docx':
            self.text = self._extract_from_docx()
        self.parsed_data["raw_text"] = self.text
        return self.text

    def _extract_from_pdf(self):
        text = ""
        try:
            with pdfplumber.open(self.filepath) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        except Exception as e:
            # Fallback to PyPDF2
            try:
                with open(self.filepath, 'rb') as file:
                    reader = PyPDF2.PdfReader(file)
                    for page in reader.pages:
                        page_text = page.extract_text()
                        if page_text:
                            text += page_text + "\n"
            except Exception as e2:
                print(f"Error reading PDF: {e2}")
        return text

    def _extract_from_docx(self):
        text = ""
        try:
            doc = docx.Document(self.filepath)
            for para in doc.paragraphs:
                text += para.text + "\n"
        except Exception as e:
            print(f"Error reading DOCX: {e}")
        return text

    def parse(self):
        self.extract_text()
        if not self.text:
            return self.parsed_data

        self.parsed_data["email"] = extract_email(self.text)
        self.parsed_data["phone"] = extract_phone(self.text)
        self.parsed_data["name"] = extract_name(self.text[:500]) # search in first 500 chars
        self.parsed_data["skills"] = extract_skills(self.text)
        
        # In a full implementation, we would extract education, projects, experience based on section headers
        # For simplicity, returning basic extraction
        
        return self.parsed_data
