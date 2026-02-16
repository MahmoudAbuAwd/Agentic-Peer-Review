"""
Review Workflow
LangGraph workflow for reviewing complete research papers.
"""

from typing import TypedDict
from langgraph.graph import StateGraph, END

from agents import (
    create_literature_agent,
    create_methodology_agent,
    create_results_agent,
    create_citation_agent,
    create_reviewer_agent
)


class ReviewState(TypedDict):
    """State for review workflow."""
    paper_content: str
    literature_feedback: str
    methodology_feedback: str
    results_feedback: str
    citation_feedback: str
    final_review: str


def literature_node(state: ReviewState) -> ReviewState:
    """Analyze literature review."""
    print("\n📚 Analyzing Literature Review...")
    agent = create_literature_agent()
    feedback = agent.analyze(state["paper_content"])
    state["literature_feedback"] = feedback
    return state


def methodology_node(state: ReviewState) -> ReviewState:
    """Analyze methodology."""
    print("\n🔬 Analyzing Methodology...")
    agent = create_methodology_agent()
    feedback = agent.analyze(state["paper_content"])
    state["methodology_feedback"] = feedback
    return state


def results_node(state: ReviewState) -> ReviewState:
    """Analyze results."""
    print("\n📊 Analyzing Results...")
    agent = create_results_agent()
    feedback = agent.analyze(state["paper_content"])
    state["results_feedback"] = feedback
    return state


def citation_node(state: ReviewState) -> ReviewState:
    """Analyze citations."""
    print("\n📖 Analyzing Citations...")
    agent = create_citation_agent()
    feedback = agent.analyze(state["paper_content"])
    state["citation_feedback"] = feedback
    return state


def reviewer_node(state: ReviewState) -> ReviewState:
    """Generate comprehensive academic review."""
    print("\n👨‍🏫 Generating Academic Review Report...")
    agent = create_reviewer_agent()
    review = agent.review(
        paper_content=state["paper_content"],
        literature_feedback=state["literature_feedback"],
        methodology_feedback=state["methodology_feedback"],
        results_feedback=state["results_feedback"],
        citation_feedback=state["citation_feedback"]
    )
    state["final_review"] = review
    return state


def create_review_workflow() -> StateGraph:
    """
    Create the review workflow graph.
    
    Flow:
    START -> Literature -> Methodology -> Results -> Citation -> Reviewer -> END
    
    Returns:
        Compiled StateGraph workflow
    """
    workflow = StateGraph(ReviewState)
    
    # Add nodes
    workflow.add_node("literature", literature_node)
    workflow.add_node("methodology", methodology_node)
    workflow.add_node("results", results_node)
    workflow.add_node("citation", citation_node)
    workflow.add_node("reviewer", reviewer_node)
    
    # Define edges (sequential flow)
    workflow.set_entry_point("literature")
    workflow.add_edge("literature", "methodology")
    workflow.add_edge("methodology", "results")
    workflow.add_edge("results", "citation")
    workflow.add_edge("citation", "reviewer")
    workflow.add_edge("reviewer", END)
    
    return workflow.compile()


def run_review_workflow(paper_content: str) -> dict:
    """
    Run the review workflow on a complete paper.
    
    Args:
        paper_content: Complete paper text
        
    Returns:
        Dictionary containing all feedback and final review
    """
    workflow = create_review_workflow()
    
    initial_state = {
        "paper_content": paper_content,
        "literature_feedback": "",
        "methodology_feedback": "",
        "results_feedback": "",
        "citation_feedback": "",
        "final_review": ""
    }
    
    print("\n🔍 Starting Academic Review Workflow...")
    print("=" * 80)
    
    final_state = workflow.invoke(initial_state)
    
    print("\n" + "=" * 80)
    print("✅ Academic Review Complete!")
    
    return final_state
