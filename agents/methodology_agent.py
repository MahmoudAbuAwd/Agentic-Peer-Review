"""
Methodology Agent
Analyzes methodology sections of research papers.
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


class MethodologyAgent:
    """Agent for analyzing methodology sections."""
    
    def __init__(self):
        """Initialize Methodology Agent."""
        self.llm = ChatGoogleGenerativeAI(
            model=settings.model_name,
            temperature=settings.temperature,
            max_output_tokens=settings.max_output_tokens,
            google_api_key=settings.google_api_key
        )
        
        # Load prompt template
        system_prompt = load_prompt("methodology_prompt.txt")
        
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
        Analyze methodology section.
        
        Args:
            paper_content: Full paper text or methodology section
            
        Returns:
            Methodology analysis
        """
        try:
            result = self.chain.invoke(paper_content)
            return result
        except Exception as e:
            return f"Error in methodology analysis: {str(e)}"


def create_methodology_agent() -> MethodologyAgent:
    """Factory function to create Methodology Agent."""
    return MethodologyAgent()
