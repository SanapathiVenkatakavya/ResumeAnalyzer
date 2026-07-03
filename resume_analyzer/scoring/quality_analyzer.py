import re

def analyze_quality(parsed_resume):
    """
    Analyze the quality of the resume text.
    """
    text = parsed_resume.get("raw_text", "")
    if not text:
        return {"score": 0, "feedback": ["Empty resume text."]}
        
    feedback = []
    score = 100
    
    # 1. Length Check
    word_count = len(text.split())
    if word_count < 200:
        feedback.append("Resume is too short. Add more details about your experience and projects.")
        score -= 20
    elif word_count > 1000:
        feedback.append("Resume might be too long. Keep it concise (1-2 pages).")
        score -= 10
        
    # 2. Action Verbs Check
    action_verbs = ["developed", "managed", "led", "created", "designed", "implemented", "optimized", "increased", "reduced"]
    found_verbs = sum(1 for verb in action_verbs if re.search(r'\b' + verb + r'\b', text, re.IGNORECASE))
    if found_verbs < 3:
        feedback.append("Use more strong action verbs (e.g., Developed, Managed, Implemented).")
        score -= 15
        
    # 3. Quantifiable Achievements Check
    percentages = re.findall(r'\d+%', text)
    numbers = re.findall(r'\$\d+|\d+\+', text)
    if not percentages and not numbers:
        feedback.append("Include more quantifiable metrics (e.g., increased sales by 20%, managed a team of 5+).")
        score -= 20
        
    # 4. Sections Check
    sections = ["experience", "education", "skills", "projects"]
    missing_sections = []
    for section in sections:
        if not re.search(r'\b' + section + r'\b', text, re.IGNORECASE):
            missing_sections.append(section.capitalize())
            
    if missing_sections:
        feedback.append(f"Missing important sections: {', '.join(missing_sections)}.")
        score -= (len(missing_sections) * 10)
        
    # Cap score
    score = max(0, score)
    
    return {
        "score": score,
        "feedback": feedback
    }
