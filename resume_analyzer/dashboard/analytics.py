import streamlit as st
import plotly.express as px
import pandas as pd

def render_dashboard(ats_results, prediction):
    st.header("Analytics Dashboard")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Overall ATS Score", f"{ats_results.get('overall_score', 0)}/100")
        
    with col2:
        st.metric("Skills Match", f"{ats_results.get('skill_score', 0)}%")
        
    with col3:
        st.metric("Shortlist Probability", f"{prediction}%")
        
    st.subheader("Score Breakdown")
    
    # Example Gauge or Bar Chart for scores
    data = {
        "Metric": ["Overall", "Skills", "Quality", "Completeness"],
        "Score": [
            ats_results.get('overall_score', 0),
            ats_results.get('skill_score', 0),
            ats_results.get('quality_score', 0),
            ats_results.get('completeness_score', 0)
        ]
    }
    df = pd.DataFrame(data)
    
    fig = px.bar(df, x="Metric", y="Score", title="Detailed Scoring Breakdown", color="Metric", text="Score")
    fig.update_traces(textposition='outside')
    fig.update_layout(yaxis=dict(range=[0, 100]))
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("Skill Gap Analysis")
    skills = ats_results.get("breakdown", {}).get("skills", {})
    
    col1, col2 = st.columns(2)
    with col1:
        st.success("Matched Skills")
        for skill in skills.get("matched", []):
            st.write(f"✅ {skill}")
            
    with col2:
        st.error("Missing Skills")
        for skill in skills.get("missing", []):
            st.write(f"❌ {skill}")
            
    st.subheader("Quality Feedback")
    feedback = ats_results.get("breakdown", {}).get("quality", {}).get("feedback", [])
    if feedback:
        for f in feedback:
            st.warning(f)
    else:
        st.success("Resume formatting and quality look excellent!")
