"""
PDF document loader for research paper processing.
Supports text extraction from PDF files using PyMuPDF.
"""

import os
from typing import Optional
import fitz  # PyMuPDF


class PDFLoader:
    """Load and extract text from PDF files."""
    
    def __init__(self, file_path: str):
        """
        Initialize PDF loader.
        
        Args:
            file_path: Path to the PDF file
        """
        self.file_path = file_path
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"PDF file not found: {file_path}")
        
        if not file_path.lower().endswith('.pdf'):
            raise ValueError("File must be a PDF")
    
    def load(self) -> str:
        """
        Extract text content from PDF.
        
        Returns:
            Extracted text content as string
        """
        try:
            doc = fitz.open(self.file_path)
            text_content = []
            
            for page_num in range(len(doc)):
                page = doc[page_num]
                text = page.get_text()
                text_content.append(f"\n--- Page {page_num + 1} ---\n{text}")
            
            doc.close()
            
            full_text = "\n".join(text_content)
            return full_text.strip()
        
        except Exception as e:
            raise RuntimeError(f"Error loading PDF: {str(e)}")
    
    def get_metadata(self) -> dict:
        """
        Extract PDF metadata.
        
        Returns:
            Dictionary containing PDF metadata
        """
        try:
            doc = fitz.open(self.file_path)
            metadata = doc.metadata
            page_count = len(doc)
            doc.close()
            
            return {
                "page_count": page_count,
                "title": metadata.get("title", ""),
                "author": metadata.get("author", ""),
                "subject": metadata.get("subject", ""),
                "creator": metadata.get("creator", ""),
                "producer": metadata.get("producer", ""),
            }
        except Exception as e:
            return {"error": f"Error extracting metadata: {str(e)}"}


def load_text_file(file_path: str) -> str:
    """
    Load text from .txt or .md files.
    
    Args:
        file_path: Path to text file
        
    Returns:
        File content as string
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()


def load_document(file_path: str) -> str:
    """
    Load document from file (PDF or text).
    
    Args:
        file_path: Path to document file
        
    Returns:
        Document content as string
    """
    ext = os.path.splitext(file_path)[1].lower()
    
    if ext == '.pdf':
        loader = PDFLoader(file_path)
        return loader.load()
    elif ext in ['.txt', '.md']:
        return load_text_file(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")
