"""
Reviewer Agent (Critic)
Synthesizes all agent feedback and provides overall paper assessment.
"""

import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

from config.settings import settings


def load_prompt(prompt_name: str) -> str:
    """Load prompt template from file."""
    prompt_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "prompts",
        prompt_name
    )
    with open(prompt_path, 'r', encoding='utf-8') as f:
        return f.read()


class ReviewerAgent:
    """Agent for overall paper review and assessment."""
    
    def __init__(self):
        """Initialize Reviewer Agent."""
        self.llm = ChatGoogleGenerativeAI(
            model=settings.model_name,
            temperature=settings.temperature,
            max_output_tokens=settings.max_output_tokens,
            google_api_key=settings.google_api_key
        )
        
        # Load prompt template
        system_prompt = load_prompt("reviewer_prompt.txt")
        
        self.prompt = PromptTemplate(
            input_variables=[
                "paper_content",
                "literature_feedback",
                "methodology_feedback",
                "results_feedback",
                "citation_feedback"
            ],
            template=system_prompt + """

PAPER CONTENT:
{paper_content}

LITERATURE REVIEW FEEDBACK:
{literature_feedback}

METHODOLOGY FEEDBACK:
{methodology_feedback}

RESULTS FEEDBACK:
{results_feedback}

CITATION FEEDBACK:
{citation_feedback}

COMPREHENSIVE REVIEW:
"""
        )
        
        # Create chain
        self.chain = self.prompt | self.llm | StrOutputParser()
    
    def review(
        self,
        paper_content: str,
        literature_feedback: str,
        methodology_feedback: str,
        results_feedback: str,
        citation_feedback: str
    ) -> str:
        """
        Provide comprehensive paper review.
        
        Args:
            paper_content: Full paper text
            literature_feedback: Literature agent analysis
            methodology_feedback: Methodology agent analysis
            results_feedback: Results agent analysis
            citation_feedback: Citation agent analysis
            
        Returns:
            Comprehensive review with readiness score
        """
        try:
            result = self.chain.invoke({
                "paper_content": paper_content,
                "literature_feedback": literature_feedback,
                "methodology_feedback": methodology_feedback,
                "results_feedback": results_feedback,
                "citation_feedback": citation_feedback
            })
            return result
        except Exception as e:
            return f"Error in reviewer analysis: {str(e)}"


def create_reviewer_agent() -> ReviewerAgent:
    """Factory function to create Reviewer Agent."""
    return ReviewerAgent()
