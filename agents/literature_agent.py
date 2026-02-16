"""
Literature Review Agent
Analyzes literature review sections of research papers.
"""

import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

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


class LiteratureAgent:
    """Agent for analyzing literature review sections."""
    
    def __init__(self):
        """Initialize Literature Review Agent."""
        self.llm = ChatGoogleGenerativeAI(
            model=settings.model_name,
            temperature=settings.temperature,
            max_output_tokens=settings.max_output_tokens,
            google_api_key=settings.google_api_key
        )
        
        # Load prompt template
        system_prompt = load_prompt("literature_prompt.txt")
        
        self.prompt = PromptTemplate(
            input_variables=["paper_content"],
            template=system_prompt + "\n\nPAPER CONTENT:\n{paper_content}\n\nANALYSIS:"
        )
        
        # Create chain
        self.chain = (
            {"paper_content": RunnablePassthrough()}
            | self.prompt
            | self.llm
            | StrOutputParser()
        )
    
    def analyze(self, paper_content: str) -> str:
        """
        Analyze literature review section.
        
        Args:
            paper_content: Full paper text or literature section
            
        Returns:
            Literature review analysis
        """
        try:
            result = self.chain.invoke(paper_content)
            return result
        except Exception as e:
            return f"Error in literature analysis: {str(e)}"


def create_literature_agent() -> LiteratureAgent:
    """Factory function to create Literature Agent."""
    return LiteratureAgent()
