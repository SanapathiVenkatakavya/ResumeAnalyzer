from typing import TypedDict, Annotated, Sequence, Literal
import operator
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph import StateGraph, START, END
from rag.chatbot import get_llm

from agents.ats_agent import ats_agent
from agents.skill_agent import skill_agent
from agents.improvement_agent import improvement_agent
from agents.career_agent import career_agent

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]
    resume_data: dict
    jd_data: dict
    next_agent: str

def supervisor_agent(state: AgentState):
    """Routes the query to the correct sub-agent."""
    llm = get_llm()
    messages = state["messages"]
    
    # We use a structured prompt to enforce a specific next step
    system_prompt = """You are a Supervisor Agent. Your job is to route the user's request to one of the following specialized agents:
- 'ats_agent': For questions about ATS score, keyword matching, or general resume rating.
- 'skill_agent': For comparing skills with the JD, finding missing skills, or gap analysis.
- 'improvement_agent': For suggesting improvements, rewriting sections, or fixing grammar.
- 'career_agent': For recommending projects, certifications, or career paths.
- 'END': If the request is fulfilled or none apply.

Respond ONLY with the exact string name of the agent to route to, or 'END'. Do not add punctuation or extra text."""
    
    response = llm.invoke([{"role": "system", "content": system_prompt}] + messages)
    next_step = response.content.strip()
    
    if next_step not in ['ats_agent', 'skill_agent', 'improvement_agent', 'career_agent']:
        next_step = 'END'
        
    return {"next_agent": next_step}

def router(state: AgentState) -> Literal["ats_agent", "skill_agent", "improvement_agent", "career_agent", "__end__"]:
    next_agent = state.get("next_agent", "END")
    if next_agent == 'END':
        return END
    return next_agent

def create_workflow():
    workflow = StateGraph(AgentState)
    
    workflow.add_node("supervisor", supervisor_agent)
    workflow.add_node("ats_agent", ats_agent)
    workflow.add_node("skill_agent", skill_agent)
    workflow.add_node("improvement_agent", improvement_agent)
    workflow.add_node("career_agent", career_agent)
    
    workflow.add_edge(START, "supervisor")
    workflow.add_conditional_edges("supervisor", router)
    
    # After a sub-agent runs, it ends the turn
    workflow.add_edge("ats_agent", END)
    workflow.add_edge("skill_agent", END)
    workflow.add_edge("improvement_agent", END)
    workflow.add_edge("career_agent", END)
    
    return workflow.compile()

# Singleton instance
agent_app = create_workflow()
