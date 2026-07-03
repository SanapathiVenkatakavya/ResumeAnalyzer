import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORAGE_DIR = os.path.join(BASE_DIR, 'storage')
RESUMES_DIR = os.path.join(STORAGE_DIR, 'resumes')
REPORTS_DIR = os.path.join(STORAGE_DIR, 'reports')
VECTOR_DB_DIR = os.path.join(STORAGE_DIR, 'vector_db')
HISTORY_DIR = os.path.join(STORAGE_DIR, 'history')

# Create necessary directories
for directory in [RESUMES_DIR, REPORTS_DIR, VECTOR_DB_DIR, HISTORY_DIR]:
    os.makedirs(directory, exist_ok=True)

# Common Skills list for basic extraction
COMMON_SKILLS = [
    "Python", "Java", "C++", "C#", "JavaScript", "TypeScript", "React", "Angular", "Vue",
    "Node.js", "Express", "Django", "Flask", "Spring Boot", "SQL", "MySQL", "PostgreSQL",
    "MongoDB", "Redis", "AWS", "Azure", "GCP", "Docker", "Kubernetes", "Git", "Linux",
    "Machine Learning", "Deep Learning", "TensorFlow", "PyTorch", "NLP", "Data Analysis",
    "Pandas", "NumPy", "Scikit-Learn", "REST API", "GraphQL", "HTML", "CSS", "Agile", "Scrum"
]
