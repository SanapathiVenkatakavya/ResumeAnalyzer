import os
import joblib
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model.pkl')

def train_dummy_model():
    """
    Train a dummy model for initial prediction if no data is available.
    """
    # Create synthetic data
    # Features: ATS_Score, Skills_Count, Experience_Years, Projects_Count, Certifications_Count
    np.random.seed(42)
    n_samples = 1000
    
    ats_scores = np.random.normal(65, 15, n_samples)
    skills_counts = np.random.poisson(10, n_samples)
    experience_years = np.random.exponential(3, n_samples)
    projects_counts = np.random.poisson(3, n_samples)
    certs_counts = np.random.poisson(1, n_samples)
    
    # Target variable generation (higher features -> higher probability of 1)
    score_metric = (ats_scores / 100) * 0.4 + (skills_counts / 20) * 0.2 + (experience_years / 10) * 0.2 + (projects_counts / 5) * 0.1 + (certs_counts / 3) * 0.1
    y = (score_metric + np.random.normal(0, 0.1, n_samples) > 0.6).astype(int)
    
    X = pd.DataFrame({
        'ats_score': ats_scores,
        'skills_count': skills_counts,
        'experience_years': experience_years,
        'projects_count': projects_counts,
        'certs_count': certs_counts
    })
    
    # Cap values to realistic max
    X['ats_score'] = X['ats_score'].clip(0, 100)
    
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X, y)
    
    joblib.dump(clf, MODEL_PATH)
    return clf

def predict_shortlisting(features):
    """
    Predict shortlisting probability based on features.
    features dict expected:
    {
        'ats_score': float,
        'skills_count': int,
        'experience_years': float,
        'projects_count': int,
        'certs_count': int
    }
    """
    if not os.path.exists(MODEL_PATH):
        train_dummy_model()
        
    clf = joblib.load(MODEL_PATH)
    
    # Basic imputation if values are missing
    input_data = pd.DataFrame([{
        'ats_score': features.get('ats_score', 50),
        'skills_count': features.get('skills_count', 5),
        'experience_years': features.get('experience_years', 0),
        'projects_count': features.get('projects_count', 0),
        'certs_count': features.get('certs_count', 0)
    }])
    
    proba = clf.predict_proba(input_data)[0][1] # Probability of class 1 (shortlisted)
    return round(proba * 100, 2)

if __name__ == "__main__":
    train_dummy_model()
