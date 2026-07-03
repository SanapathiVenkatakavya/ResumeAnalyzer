from langchain_core.messages import SystemMessage
from rag.chatbot import get_llm
import json

def skill_agent(state):
    """Compares Resume and JD to identify skill gaps."""
    llm = get_llm()
    messages = state["messages"]
    resume_data = state.get("resume_data", {})
    jd_data = state.get("jd_data", {})
    
    prompt = f"""You are a Skill Gap Analysis Agent.
Compare the skills in the candidate's resume with the requirements in the job description.
Resume Skills: {json.dumps(resume_data.get('skills', []))}
JD Skills: {json.dumps(jd_data.get('skills', []))}

Identify matched skills, missing skills, and provide a recommended learning priority for the missing skills."""

    response = llm.invoke([SystemMessage(content=prompt)] + messages)
    return {"messages": [response]}
