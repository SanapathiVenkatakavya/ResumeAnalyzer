import re
import spacy
from utils.constants import COMMON_SKILLS

try:
    nlp = spacy.load("en_core_web_sm")
except:
    nlp = None

def extract_email(text):
    email = re.findall(r"([^@|\s]+@[^@]+\.[^@|\s]+)", text)
    if email:
        try:
            return email[0].split()[0].strip(';')
        except IndexError:
            return None
    return None

def extract_phone(text):
    phone = re.findall(r"(?:(?:\+?([1-9]|[0-9][0-9]|[0-9][0-9][0-9])\s*(?:[.-]\s*)?)?(?:\(\s*([2-9]1[02-9]|[2-9][02-8]1|[2-9][02-8][02-9])\s*\)|([0-9][1-9]|[0-9]1[02-9]|[2-9][02-8]1|[2-9][02-8][02-9]))\s*(?:[.-]\s*)?)?([2-9]1[02-9]|[2-9][02-9]1|[2-9][02-9]{2})\s*(?:[.-]\s*)?([0-9]{4})(?:\s*(?:#|x\.?|ext\.?|extension)\s*(\d+))?", text)
    if phone:
        number = ''.join(phone[0])
        if len(number) > 9:
            return '+' + number
    
    # Simpler regex fallback
    phone_pattern = re.compile(r'\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b')
    match = phone_pattern.search(text)
    if match:
        return match.group()
    return None

def extract_skills(text):
    skills = []
    if not text:
        return skills
    
    # NLP extraction (Noun Chunks)
    if nlp:
        doc = nlp(text)
        for token in doc:
            if token.pos_ == "PROPN":
                if token.text in COMMON_SKILLS and token.text not in skills:
                    skills.append(token.text)
                    
    # Direct matching
    for skill in COMMON_SKILLS:
        if re.search(r'\b' + re.escape(skill) + r'\b', text, re.IGNORECASE):
            if skill not in skills:
                skills.append(skill)
                
    return skills

def extract_name(text):
    if not nlp:
        return "Unknown"
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text
    return "Unknown"
