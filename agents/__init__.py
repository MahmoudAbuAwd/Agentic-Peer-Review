"""Agents module for research paper analysis."""

from .literature_agent import LiteratureAgent, create_literature_agent
from .methodology_agent import MethodologyAgent, create_methodology_agent
from .results_agent import ResultsAgent, create_results_agent
from .citation_agent import CitationAgent, create_citation_agent
from .reviewer_agent import ReviewerAgent, create_reviewer_agent

__all__ = [
    "LiteratureAgent",
    "MethodologyAgent",
    "ResultsAgent",
    "CitationAgent",
    "ReviewerAgent",
    "create_literature_agent",
    "create_methodology_agent",
    "create_results_agent",
    "create_citation_agent",
    "create_reviewer_agent",
]
