from langchain_core.messages import SystemMessage
from rag.chatbot import get_llm

def improvement_agent(state):
    """Suggests improvements and rewrites sections."""
    llm = get_llm()
    messages = state["messages"]
    resume_data = state.get("resume_data", {})
    
    prompt = f"""You are a Resume Improvement Agent.
Review the following resume data and suggest concrete improvements.
Specifically, provide improved, action-oriented versions of their summary or experience bullets.
Resume text excerpt: {resume_data.get('raw_text', '')[:2000]}"""

    response = llm.invoke([SystemMessage(content=prompt)] + messages)
    return {"messages": [response]}
