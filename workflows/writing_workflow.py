"""
Writing Workflow
LangGraph workflow for writing/improving research papers.
"""

from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
import operator
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.writing_agents import (
    create_literature_writing_agent,
    create_methodology_writing_agent,
    create_results_writing_agent,
    create_citation_writing_agent,
    create_writing_coach_agent
)


class WritingState(TypedDict):
    """State for writing workflow."""
    paper_content: str
    literature_feedback: str
    methodology_feedback: str
    results_feedback: str
    citation_feedback: str
    final_review: str
    iteration: int
    max_iterations: int


def literature_node(state: WritingState) -> WritingState:
    """Provide improvement suggestions for literature review."""
    print("\n📚 Improving Literature Review...")
    agent = create_literature_writing_agent()
    feedback = agent.invoke(state["paper_content"])
    state["literature_feedback"] = feedback
    return state


def methodology_node(state: WritingState) -> WritingState:
    """Provide improvement suggestions for methodology."""
    print("\n🔬 Improving Methodology...")
    agent = create_methodology_writing_agent()
    feedback = agent.invoke(state["paper_content"])
    state["methodology_feedback"] = feedback
    return state


def results_node(state: WritingState) -> WritingState:
    """Provide improvement suggestions for results."""
    print("\n📊 Improving Results...")
    agent = create_results_writing_agent()
    feedback = agent.invoke(state["paper_content"])
    state["results_feedback"] = feedback
    return state


def citation_node(state: WritingState) -> WritingState:
    """Provide improvement suggestions for citations."""
    print("\n📖 Improving Citations...")
    agent = create_citation_writing_agent()
    feedback = agent.invoke(state["paper_content"])
    state["citation_feedback"] = feedback
    return state


def reviewer_node(state: WritingState) -> WritingState:
    """Generate comprehensive improvement plan."""
    print("\n👨‍🏫 Creating Improvement Plan...")
    agent = create_writing_coach_agent()
    review = agent.invoke({
        "paper_text": state["paper_content"],
        "literature_feedback": state["literature_feedback"],
        "methodology_feedback": state["methodology_feedback"],
        "results_feedback": state["results_feedback"],
        "citation_feedback": state["citation_feedback"]
    })
    state["final_review"] = review
    state["iteration"] += 1
    return state


def should_continue(state: WritingState) -> str:
    """Determine if another iteration is needed."""
    # For writing mode, we typically run once
    # Can be extended to support revision loops based on readiness score
    return "end"


def create_writing_workflow() -> StateGraph:
    """
    Create the writing workflow graph.
    
    Flow:
    START -> Literature -> Methodology -> Results -> Citation -> Reviewer -> END
    
    Returns:
        Compiled StateGraph workflow
    """
    workflow = StateGraph(WritingState)
    
    # Add nodes
    workflow.add_node("literature", literature_node)
    workflow.add_node("methodology", methodology_node)
    workflow.add_node("results", results_node)
    workflow.add_node("citation", citation_node)
    workflow.add_node("reviewer", reviewer_node)
    
    # Define edges
    workflow.set_entry_point("literature")
    workflow.add_edge("literature", "methodology")
    workflow.add_edge("methodology", "results")
    workflow.add_edge("results", "citation")
    workflow.add_edge("citation", "reviewer")
    
    # Conditional edge for potential revision loops
    workflow.add_conditional_edges(
        "reviewer",
        should_continue,
        {
            "end": END,
            "continue": "literature"  # Loop back if needed
        }
    )
    
    return workflow.compile()


def run_writing_workflow(paper_content: str, max_iterations: int = 1) -> dict:
    """
    Run the writing workflow on paper content.
    
    Args:
        paper_content: Paper text or sections to analyze
        max_iterations: Maximum number of revision iterations
        
    Returns:
        Dictionary containing all feedback and final review
    """
    workflow = create_writing_workflow()
    
    initial_state = {
        "paper_content": paper_content,
        "literature_feedback": "",
        "methodology_feedback": "",
        "results_feedback": "",
        "citation_feedback": "",
        "final_review": "",
        "iteration": 0,
        "max_iterations": max_iterations
    }
    
    print("\n🚀 Starting Writing Workflow...")
    print("=" * 80)
    
    final_state = workflow.invoke(initial_state)
    
    print("\n" + "=" * 80)
    print("✅ Writing Workflow Complete!")
    
    return final_state
