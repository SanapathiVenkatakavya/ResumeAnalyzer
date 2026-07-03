from langchain_core.messages import SystemMessage
from rag.chatbot import get_llm

def career_agent(state):
    """Recommends career paths, projects, and certifications."""
    llm = get_llm()
    messages = state["messages"]
    resume_data = state.get("resume_data", {})
    
    prompt = f"""You are a Career Coach Agent.
Based on the user's resume data and query, recommend projects, certifications, and a general career roadmap.
Resume Summary: {resume_data.get('skills', [])}
Make it practical and specific."""

    response = llm.invoke([SystemMessage(content=prompt)] + messages)
    return {"messages": [response]}
