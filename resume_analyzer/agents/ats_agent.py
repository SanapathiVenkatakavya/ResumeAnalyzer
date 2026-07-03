from langchain_core.messages import HumanMessage, SystemMessage
from rag.chatbot import get_llm
import json

def ats_agent(state):
    """Analyzes the ATS Score and Keyword Matching."""
    llm = get_llm()
    messages = state["messages"]
    resume_data = state.get("resume_data", "No resume provided.")
    jd_data = state.get("jd_data", "No JD provided.")
    
    prompt = f"""You are an ATS Expert Agent.
Analyze the following resume against the job description and calculate a detailed ATS score breakdown.
Resume: {json.dumps(resume_data)[:2000]}
JD: {json.dumps(jd_data)[:1000]}

Provide the analysis as a clear, formatted summary focusing on ATS optimization."""

    response = llm.invoke([SystemMessage(content=prompt)] + messages)
    return {"messages": [response]}
