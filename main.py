"""
Research Paper Assistant - Main Entry Point
Agentic system for academic paper writing and review using LangChain, LangGraph, and Gemini 2.5 Flash.
"""

import sys
import os
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from config import settings
from loaders import load_document
from workflows import run_writing_workflow, run_review_workflow


def print_banner():
    """Print application banner."""
    print("\n" + "=" * 80)
    print("🎓 RESEARCH PAPER ASSISTANT")
    print("AI-Powered Academic Paper Writing & Review System")
    print("Powered by LangChain, LangGraph & Gemini 2.5 Flash")
    print("=" * 80 + "\n")


def validate_configuration():
    """Validate that API keys and configuration are set up."""
    if not settings.validate_api_key():
        print("❌ ERROR: Google API Key not configured!")
        print("\nPlease follow these steps:")
        print("1. Copy .env.example to .env")
        print("2. Add your Google Gemini API key to .env")
        print("3. Get API key from: https://aistudio.google.com/app/apikey")
        print("\nExample .env file:")
        print("GOOGLE_API_KEY=your_actual_api_key_here")
        sys.exit(1)
    
    print("✅ Configuration validated successfully\n")


def get_mode_selection() -> int:
    """Get mode selection from user."""
    print("SELECT MODE:")
    print("  1️⃣  Writing/Improving Mode - Improve paper sections and drafts")
    print("  2️⃣  Paper Review Mode - Analyze complete research paper")
    print()
    
    while True:
        try:
            mode = input("Enter mode (1 or 2): ").strip()
            if mode in ["1", "2"]:
                return int(mode)
            print("❌ Invalid input. Please enter 1 or 2.")
        except KeyboardInterrupt:
            print("\n\n👋 Exiting...")
            sys.exit(0)
        except Exception:
            print("❌ Invalid input. Please enter 1 or 2.")


def get_input_content(mode: int) -> str:
    """Get paper content from user."""
    print("\n" + "-" * 80)
    
    if mode == 1:
        print("WRITING/IMPROVING MODE")
        print("\nYou can provide:")
        print("  • Draft paper sections")
        print("  • Notes and outlines")
        print("  • Results tables and experimental descriptions")
    else:
        print("PAPER REVIEW MODE")
        print("\nUpload your complete research paper for academic review")
    
    print("\nINPUT OPTIONS:")
    print("  1. Load from file (PDF, TXT, MD)")
    print("  2. Paste text directly")
    print()
    
    choice = input("Select input method (1 or 2): ").strip()
    
    if choice == "1":
        file_path = input("\nEnter file path: ").strip().strip('"').strip("'")
        
        if not os.path.exists(file_path):
            print(f"❌ ERROR: File not found: {file_path}")
            sys.exit(1)
        
        try:
            print(f"\n📄 Loading document: {file_path}")
            content = load_document(file_path)
            print(f"✅ Loaded {len(content)} characters")
            return content
        except Exception as e:
            print(f"❌ ERROR loading file: {str(e)}")
            sys.exit(1)
    
    elif choice == "2":
        print("\n📝 Paste your paper content below.")
        print("Press Ctrl+D (Linux/Mac) or Ctrl+Z then Enter (Windows) when done:")
        print("-" * 80)
        
        lines = []
        try:
            while True:
                line = input()
                lines.append(line)
        except EOFError:
            pass
        except KeyboardInterrupt:
            print("\n\n👋 Exiting...")
            sys.exit(0)
        
        content = "\n".join(lines).strip()
        
        if not content:
            print("❌ ERROR: No content provided")
            sys.exit(1)
        
        print(f"\n✅ Received {len(content)} characters")
        return content
    
    else:
        print("❌ Invalid choice")
        sys.exit(1)


def format_output(result: dict):
    """Format and print workflow results."""
    print("\n" + "=" * 80)
    print("📋 ANALYSIS RESULTS")
    print("=" * 80)
    
    # Literature feedback
    if result.get("literature_feedback"):
        print("\n" + "─" * 80)
        print("📚 LITERATURE REVIEW ANALYSIS")
        print("─" * 80)
        print(result["literature_feedback"])
    
    # Methodology feedback
    if result.get("methodology_feedback"):
        print("\n" + "─" * 80)
        print("🔬 METHODOLOGY ANALYSIS")
        print("─" * 80)
        print(result["methodology_feedback"])
    
    # Results feedback
    if result.get("results_feedback"):
        print("\n" + "─" * 80)
        print("📊 RESULTS ANALYSIS")
        print("─" * 80)
        print(result["results_feedback"])
    
    # Citation feedback
    if result.get("citation_feedback"):
        print("\n" + "─" * 80)
        print("📖 CITATION ANALYSIS")
        print("─" * 80)
        print(result["citation_feedback"])
    
    # Final review
    if result.get("final_review"):
        print("\n" + "=" * 80)
        print("🎯 COMPREHENSIVE ACADEMIC REVIEW")
        print("=" * 80)
        print(result["final_review"])
    
    print("\n" + "=" * 80)
    print("✅ Analysis Complete!")
    print("=" * 80 + "\n")


def save_results(result: dict, output_file: str = "paper_review_report.txt"):
    """Save results to file."""
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("RESEARCH PAPER ASSISTANT - ANALYSIS REPORT\n")
            f.write("=" * 80 + "\n\n")
            
            if result.get("literature_feedback"):
                f.write("─" * 80 + "\n")
                f.write("LITERATURE REVIEW ANALYSIS\n")
                f.write("─" * 80 + "\n")
                f.write(result["literature_feedback"] + "\n\n")
            
            if result.get("methodology_feedback"):
                f.write("─" * 80 + "\n")
                f.write("METHODOLOGY ANALYSIS\n")
                f.write("─" * 80 + "\n")
                f.write(result["methodology_feedback"] + "\n\n")
            
            if result.get("results_feedback"):
                f.write("─" * 80 + "\n")
                f.write("RESULTS ANALYSIS\n")
                f.write("─" * 80 + "\n")
                f.write(result["results_feedback"] + "\n\n")
            
            if result.get("citation_feedback"):
                f.write("─" * 80 + "\n")
                f.write("CITATION ANALYSIS\n")
                f.write("─" * 80 + "\n")
                f.write(result["citation_feedback"] + "\n\n")
            
            if result.get("final_review"):
                f.write("=" * 80 + "\n")
                f.write("COMPREHENSIVE ACADEMIC REVIEW\n")
                f.write("=" * 80 + "\n")
                f.write(result["final_review"] + "\n\n")
        
        print(f"💾 Report saved to: {output_file}")
    
    except Exception as e:
        print(f"⚠️  Warning: Could not save report to file: {str(e)}")


def main():
    """Main application entry point."""
    try:
        # Print banner
        print_banner()
        
        # Validate configuration
        validate_configuration()
        
        # Get mode selection
        mode = get_mode_selection()
        
        # Get input content
        paper_content = get_input_content(mode)
        
        # Run appropriate workflow
        if mode == 1:
            print("\n🚀 Running Writing/Improving Workflow...")
            result = run_writing_workflow(paper_content)
        else:
            print("\n🔍 Running Paper Review Workflow...")
            result = run_review_workflow(paper_content)
        
        # Display results
        format_output(result)
        
        # Ask if user wants to save
        save_choice = input("💾 Save report to file? (y/n): ").strip().lower()
        if save_choice == 'y':
            output_file = input("Enter filename (default: paper_review_report.txt): ").strip()
            if not output_file:
                output_file = "paper_review_report.txt"
            save_results(result, output_file)
        
        print("\n👋 Thank you for using Research Paper Assistant!")
    
    except KeyboardInterrupt:
        print("\n\n👋 Exiting...")
        sys.exit(0)
    
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        if settings.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
