import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from utils.constants import REPORTS_DIR

def generate_pdf_report(resume_data, ats_results, report_name="Resume_Report.pdf"):
    """
    Generates a PDF report containing ATS Score, Skill Gap, etc.
    """
    filepath = os.path.join(REPORTS_DIR, report_name)
    c = canvas.Canvas(filepath, pagesize=letter)
    width, height = letter
    
    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "AI-Powered Agentic Resume Analysis Report")
    
    # Candidate Info
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 90, f"Name: {resume_data.get('name', 'N/A')}")
    c.drawString(50, height - 110, f"Email: {resume_data.get('email', 'N/A')}")
    
    # ATS Score
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 150, "ATS Score Breakdown")
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 170, f"Overall Score: {ats_results.get('overall_score', 0)}/100")
    c.drawString(50, height - 190, f"Skills Match: {ats_results.get('skill_score', 0)}%")
    c.drawString(50, height - 210, f"Quality Score: {ats_results.get('quality_score', 0)}/100")
    
    # Skills
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 250, "Skills Match Analysis")
    skills = ats_results.get("breakdown", {}).get("skills", {})
    c.setFont("Helvetica", 10)
    c.drawString(50, height - 270, f"Matched: {', '.join(skills.get('matched', []))[:80]}...")
    c.drawString(50, height - 290, f"Missing: {', '.join(skills.get('missing', []))[:80]}...")
    
    # Quality Feedback
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 330, "Quality Feedback")
    feedback = ats_results.get("breakdown", {}).get("quality", {}).get("feedback", [])
    y_pos = height - 350
    c.setFont("Helvetica", 10)
    for item in feedback[:5]: # limit to 5
        c.drawString(50, y_pos, f"- {item}")
        y_pos -= 20
        
    c.save()
    return filepath
