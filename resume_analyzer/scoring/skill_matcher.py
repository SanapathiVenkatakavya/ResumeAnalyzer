def match_skills(resume_skills, jd_skills):
    """
    Compare resume skills and JD skills to find matches and gaps.
    """
    resume_skills_set = set(s.lower() for s in resume_skills)
    jd_skills_set = set(s.lower() for s in jd_skills)
    
    # Original casing for output
    resume_map = {s.lower(): s for s in resume_skills}
    jd_map = {s.lower(): s for s in jd_skills}
    
    matched_lower = resume_skills_set.intersection(jd_skills_set)
    missing_lower = jd_skills_set - resume_skills_set
    extra_lower = resume_skills_set - jd_skills_set
    
    matched = [jd_map[s] for s in matched_lower]
    missing = [jd_map[s] for s in missing_lower]
    extra = [resume_map[s] for s in extra_lower]
    
    return {
        "matched": matched,
        "missing": missing,
        "extra": extra,
        "match_percentage": len(matched) / len(jd_skills_set) * 100 if jd_skills_set else 100.0
    }
