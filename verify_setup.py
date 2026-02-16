"""
Setup Verification Script
Run this to verify your installation and configuration.
"""

import sys
from pathlib import Path

def print_header(text):
    """Print formatted header."""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70)

def check_dependencies():
    """Check if required packages are installed."""
    print_header("Checking Dependencies")
    
    required_packages = [
        "langchain",
        "langchain_google_genai",
        "langgraph",
        "google.generativeai",
        "fitz",  # PyMuPDF
        "pypdf",
        "dotenv",
        "pydantic",
        "pydantic_settings"
    ]
    
    missing = []
    for package in required_packages:
        try:
            if package == "fitz":
                __import__("fitz")
            elif package == "dotenv":
                __import__("dotenv")
            elif package == "pydantic_settings":
                __import__("pydantic_settings")
            elif package == "google.generativeai":
                __import__("google.generativeai")
            else:
                __import__(package)
            print(f"  ✅ {package:<30} - Installed")
        except ImportError:
            print(f"  ❌ {package:<30} - Missing")
            missing.append(package)
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("\nRun: pip install -r requirements.txt")
        return False
    
    print("\n✅ All dependencies installed!")
    return True

def check_configuration():
    """Check if configuration is set up."""
    print_header("Checking Configuration")
    
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if not env_example.exists():
        print("  ❌ .env.example not found")
        return False
    else:
        print("  ✅ .env.example exists")
    
    if not env_file.exists():
        print("  ⚠️  .env file not found")
        print("\nCreate .env file:")
        print("  1. Copy .env.example to .env")
        print("  2. Add your Gemini API key")
        print("  3. Get key from: https://aistudio.google.com/app/apikey")
        return False
    else:
        print("  ✅ .env file exists")
    
    # Try to load configuration
    try:
        sys.path.insert(0, str(Path(__file__).parent))
        from config import settings
        
        if settings.validate_api_key():
            print("  ✅ API key configured")
            print(f"  ✅ Model: {settings.model_name}")
            print(f"  ✅ Temperature: {settings.temperature}")
            return True
        else:
            print("  ❌ API key not configured or invalid")
            print("\nEdit .env and set:")
            print("  GOOGLE_API_KEY=your_actual_api_key_here")
            return False
    except Exception as e:
        print(f"  ❌ Configuration error: {str(e)}")
        return False

def check_project_structure():
    """Check if project structure is complete."""
    print_header("Checking Project Structure")
    
    required_dirs = [
        "agents",
        "workflows",
        "prompts",
        "loaders",
        "config"
    ]
    
    required_files = [
        "main.py",
        "requirements.txt",
        "README.md",
        "agents/__init__.py",
        "agents/literature_agent.py",
        "agents/methodology_agent.py",
        "agents/results_agent.py",
        "agents/citation_agent.py",
        "agents/reviewer_agent.py",
        "workflows/__init__.py",
        "workflows/writing_workflow.py",
        "workflows/review_workflow.py",
        "config/__init__.py",
        "config/settings.py",
        "loaders/__init__.py",
        "loaders/pdf_loader.py",
        "prompts/literature_prompt.txt",
        "prompts/methodology_prompt.txt",
        "prompts/results_prompt.txt",
        "prompts/citation_prompt.txt",
        "prompts/reviewer_prompt.txt"
    ]
    
    all_good = True
    
    for directory in required_dirs:
        path = Path(directory)
        if path.exists() and path.is_dir():
            print(f"  ✅ {directory}/ directory exists")
        else:
            print(f"  ❌ {directory}/ directory missing")
            all_good = False
    
    for file_path in required_files:
        path = Path(file_path)
        if path.exists() and path.is_file():
            print(f"  ✅ {file_path}")
        else:
            print(f"  ❌ {file_path} missing")
            all_good = False
    
    return all_good

def test_agents():
    """Test if agents can be imported."""
    print_header("Testing Agent Imports")
    
    try:
        sys.path.insert(0, str(Path(__file__).parent))
        
        from agents import (
            create_literature_agent,
            create_methodology_agent,
            create_results_agent,
            create_citation_agent,
            create_reviewer_agent
        )
        
        print("  ✅ All agents imported successfully")
        return True
    
    except Exception as e:
        print(f"  ❌ Agent import error: {str(e)}")
        return False

def test_workflows():
    """Test if workflows can be imported."""
    print_header("Testing Workflow Imports")
    
    try:
        from workflows import (
            run_writing_workflow,
            run_review_workflow
        )
        
        print("  ✅ All workflows imported successfully")
        return True
    
    except Exception as e:
        print(f"  ❌ Workflow import error: {str(e)}")
        return False

def main():
    """Run all verification checks."""
    print("\n" + "=" * 70)
    print("  🔍 RESEARCH PAPER ASSISTANT - SETUP VERIFICATION")
    print("=" * 70)
    
    checks = [
        ("Dependencies", check_dependencies),
        ("Project Structure", check_project_structure),
        ("Configuration", check_configuration),
        ("Agent Imports", test_agents),
        ("Workflow Imports", test_workflows)
    ]
    
    results = {}
    for name, check_func in checks:
        try:
            results[name] = check_func()
        except Exception as e:
            print(f"\n❌ Error in {name}: {str(e)}")
            results[name] = False
    
    # Summary
    print_header("Verification Summary")
    
    all_passed = True
    for name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"  {status:<10} {name}")
        if not passed:
            all_passed = False
    
    print("\n" + "=" * 70)
    
    if all_passed:
        print("\n🎉 SUCCESS! Your system is ready to use!")
        print("\nNext steps:")
        print("  1. Run: python main.py")
        print("  2. Select mode (1 or 2)")
        print("  3. Provide paper content")
        print("\nSee QUICKSTART.md for detailed usage instructions.")
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        print("\nCommon solutions:")
        print("  • Install dependencies: pip install -r requirements.txt")
        print("  • Configure API key in .env file")
        print("  • Ensure all project files are present")
    
    print("\n" + "=" * 70 + "\n")

if __name__ == "__main__":
    main()
