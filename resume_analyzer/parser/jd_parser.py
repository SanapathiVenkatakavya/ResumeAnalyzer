import os
import PyPDF2
import docx

from parser.extractor import extract_skills

class JDParser:
    def __init__(self, filepath_or_text, is_file=True):
        self.input_data = filepath_or_text
        self.is_file = is_file
        self.text = ""
        self.parsed_data = {
            "skills": [],
            "raw_text": ""
        }

    def extract_text(self):
        if not self.is_file:
            self.text = self.input_data
        else:
            ext = os.path.splitext(self.input_data)[1].lower()
            if ext == '.pdf':
                self.text = self._extract_from_pdf()
            elif ext == '.docx':
                self.text = self._extract_from_docx()
            elif ext == '.txt':
                with open(self.input_data, 'r', encoding='utf-8') as f:
                    self.text = f.read()
                    
        self.parsed_data["raw_text"] = self.text
        return self.text

    def _extract_from_pdf(self):
        text = ""
        try:
            with open(self.input_data, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                for page in reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        except Exception as e:
            print(f"Error reading PDF JD: {e}")
        return text

    def _extract_from_docx(self):
        text = ""
        try:
            doc = docx.Document(self.input_data)
            for para in doc.paragraphs:
                text += para.text + "\n"
        except Exception as e:
            print(f"Error reading DOCX JD: {e}")
        return text

    def parse(self):
        self.extract_text()
        if not self.text:
            return self.parsed_data

        self.parsed_data["skills"] = extract_skills(self.text)
        return self.parsed_data
