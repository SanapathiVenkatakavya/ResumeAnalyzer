from scoring.skill_matcher import match_skills
from scoring.quality_analyzer import analyze_quality

def calculate_ats_score(parsed_resume, parsed_jd):
    """
    Calculate ATS score based on multiple criteria.
    1. Keyword/Skills Matching (55%)
    2. Quality/Formatting (20%)
    3. Completeness (25%)
    """
    resume_skills = parsed_resume.get("skills", [])
    jd_skills = parsed_jd.get("skills", [])
    
    # 1. Skills Matching
    skill_analysis = match_skills(resume_skills, jd_skills)
    skill_score = skill_analysis["match_percentage"]
    
    # 2. Quality Analysis
    quality_analysis = analyze_quality(parsed_resume)
    quality_score = quality_analysis["score"]
    
    # 3. Completeness (Email, Phone, Name, etc.)
    completeness = 0
    if parsed_resume.get("email"): completeness += 30
    if parsed_resume.get("phone"): completeness += 30
    if parsed_resume.get("name") and parsed_resume.get("name") != "Unknown": completeness += 40
    
    # Weighted calculation
    overall_score = (skill_score * 0.55) + (quality_score * 0.20) + (completeness * 0.25)
    overall_score = round(min(overall_score, 100), 2)
    
    return {
        "overall_score": overall_score,
        "skill_score": round(skill_score, 2),
        "quality_score": round(quality_score, 2),
        "completeness_score": completeness,
        "breakdown": {
            "skills": skill_analysis,
            "quality": quality_analysis
        }
    }
