"""
Writing-mode agents that provide improvement suggestions rather than critique.
"""
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from config.settings import get_settings
import os


def load_writing_prompt(prompt_name: str) -> str:
    """Load a writing-mode prompt template from the prompts directory."""
    prompt_file = os.path.join(
        os.path.dirname(__file__),
        "..",
        "prompts",
        f"{prompt_name}_writing_prompt.txt"
    )
    with open(prompt_file, 'r', encoding='utf-8') as f:
        return f.read()


def create_literature_writing_agent():
    """Create an agent for improving literature review sections."""
    settings = get_settings()
    llm = ChatGoogleGenerativeAI(
        model=settings.model_name,
        temperature=settings.temperature,
        max_output_tokens=settings.max_output_tokens,
        google_api_key=settings.google_api_key
    )
    
    prompt_template = load_writing_prompt("literature")
    
    prompt = PromptTemplate(
        template=prompt_template + "\n\nPAPER TEXT:\n{paper_text}\n\nYour improvement suggestions:",
        input_variables=["paper_text"]
    )
    
    chain = (
        {"paper_text": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return chain


def create_methodology_writing_agent():
    """Create an agent for improving methodology sections."""
    settings = get_settings()
    llm = ChatGoogleGenerativeAI(
        model=settings.model_name,
        temperature=settings.temperature,
        max_output_tokens=settings.max_output_tokens,
        google_api_key=settings.google_api_key
    )
    
    prompt_template = load_writing_prompt("methodology")
    
    prompt = PromptTemplate(
        template=prompt_template + "\n\nPAPER TEXT:\n{paper_text}\n\nYour improvement suggestions:",
        input_variables=["paper_text"]
    )
    
    chain = (
        {"paper_text": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return chain


def create_results_writing_agent():
    """Create an agent for improving results sections."""
    settings = get_settings()
    llm = ChatGoogleGenerativeAI(
        model=settings.model_name,
        temperature=settings.temperature,
        max_output_tokens=settings.max_output_tokens,
        google_api_key=settings.google_api_key
    )
    
    prompt_template = load_writing_prompt("results")
    
    prompt = PromptTemplate(
        template=prompt_template + "\n\nPAPER TEXT:\n{paper_text}\n\nYour improvement suggestions:",
        input_variables=["paper_text"]
    )
    
    chain = (
        {"paper_text": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return chain


def create_citation_writing_agent():
    """Create an agent for improving citations."""
    settings = get_settings()
    llm = ChatGoogleGenerativeAI(
        model=settings.model_name,
        temperature=settings.temperature,
        max_output_tokens=settings.max_output_tokens,
        google_api_key=settings.google_api_key
    )
    
    prompt_template = load_writing_prompt("citation")
    
    prompt = PromptTemplate(
        template=prompt_template + "\n\nPAPER TEXT:\n{paper_text}\n\nYour improvement suggestions:",
        input_variables=["paper_text"]
    )
    
    chain = (
        {"paper_text": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return chain


def create_writing_coach_agent():
    """Create a comprehensive writing coach agent."""
    settings = get_settings()
    llm = ChatGoogleGenerativeAI(
        model=settings.model_name,
        temperature=settings.temperature,
        max_output_tokens=settings.max_output_tokens,
        google_api_key=settings.google_api_key
    )
    
    prompt_template = load_writing_prompt("reviewer")
    
    prompt = PromptTemplate(
        template=prompt_template + "\n\nPAPER TEXT:\n{paper_text}\n\nLITERATURE FEEDBACK:\n{literature_feedback}\n\nMETHODOLOGY FEEDBACK:\n{methodology_feedback}\n\nRESULTS FEEDBACK:\n{results_feedback}\n\nCITATION FEEDBACK:\n{citation_feedback}\n\nYour comprehensive improvement plan:",
        input_variables=["paper_text", "literature_feedback", "methodology_feedback", "results_feedback", "citation_feedback"]
    )
    
    chain = (
        prompt
        | llm
        | StrOutputParser()
    )
    
    return chain
