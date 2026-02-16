# 🎓 Research Paper Assistant

**AI-Powered Academic Paper Writing & Review System**

A production-ready agentic system for academic paper writing assistance and pre-submission evaluation. Built with **LangChain**, **LangGraph**, and **Gemini 2.5 Flash**, this system acts as a senior academic reviewer to improve paper quality and reduce reviewer rejection.

---

## ✨ Features

### 🎯 Two Operational Modes

#### 1️⃣ **Writing/Improving Mode**
- Helps write and refine paper sections
- Analyzes draft content, notes, and experimental descriptions
- Provides actionable feedback for improvement
- Supports iterative refinement

#### 2️⃣ **Paper Review Mode**
- Acts as an academic journal/conference reviewer
- Analyzes complete research papers
- Generates comprehensive review reports
- Estimates rejection risk and readiness score

### 🤖 Five Specialized AI Agents

1. **📚 Literature Review Agent**
   - Evaluates research gap identification
   - Checks citation coverage and quality
   - Identifies missing key references
   - Assesses literature synthesis

2. **🔬 Methodology Agent**
   - Analyzes experimental design
   - Evaluates reproducibility
   - Checks technical soundness
   - Identifies missing implementation details

3. **📊 Results Analysis Agent**
   - Validates claims vs evidence
   - Checks statistical significance
   - Identifies missing experiments
   - Evaluates result completeness

4. **📖 Citation Agent**
   - Validates citation formatting (APA, IEEE, ACM)
   - Checks reference completeness
   - Identifies citation placement issues
   - Detects orphaned references

5. **👨‍🏫 Reviewer Agent (Critic)**
   - Synthesizes all agent feedback
   - Provides overall paper assessment
   - Estimates rejection risk
   - Generates readiness score (0-100)

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      User Input                              │
│         (Paper Draft / PDF / Text Sections)                  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
         ┌───────────────────────────────┐
         │    LangGraph State Machine    │
         └───────────────┬───────────────┘
                         │
         ┌───────────────▼───────────────┐
         │   Literature Review Agent     │
         │   (Analyze Related Work)      │
         └───────────────┬───────────────┘
                         │
         ┌───────────────▼───────────────┐
         │    Methodology Agent          │
         │   (Analyze Methods)           │
         └───────────────┬───────────────┘
                         │
         ┌───────────────▼───────────────┐
         │    Results Analysis Agent     │
         │   (Analyze Findings)          │
         └───────────────┬───────────────┘
                         │
         ┌───────────────▼───────────────┐
         │      Citation Agent           │
         │   (Validate References)       │
         └───────────────┬───────────────┘
                         │
         ┌───────────────▼───────────────┐
         │     Reviewer Agent            │
         │  (Comprehensive Review)       │
         └───────────────┬───────────────┘
                         │
                         ▼
         ┌───────────────────────────────┐
         │   Academic Review Report      │
         │ • Strengths & Weaknesses      │
         │ • Major/Minor Concerns        │
         │ • Rejection Risk Assessment   │
         │ • Readiness Score (0-100)     │
         │ • Actionable Recommendations  │
         └───────────────────────────────┘
```

---

## 📦 Installation

### Prerequisites

- Python 3.9 or higher
- Google Gemini API key ([Get one here](https://aistudio.google.com/app/apikey))

### Setup Steps

1. **Clone or download the project**
   ```bash
   cd research_paper_assistant
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure API key**
   ```bash
   # Copy the example environment file
   cp .env.example .env
   
   # Edit .env and add your Gemini API key
   # GOOGLE_API_KEY=your_actual_api_key_here
   ```

---

## 🚀 Usage

### Quick Start

Run the main application:

```bash
python main.py
```

### Mode Selection

You'll be prompted to select a mode:

```
SELECT MODE:
  1️⃣  Writing/Improving Mode - Improve paper sections and drafts
  2️⃣  Paper Review Mode - Analyze complete research paper

Enter mode (1 or 2):
```

### Input Options

#### Option 1: Load from File
- Supports PDF, TXT, and MD files
- Enter the file path when prompted

```
Enter file path: /path/to/your/paper.pdf
```

#### Option 2: Paste Text Directly
- Paste your paper content
- Press `Ctrl+D` (Linux/Mac) or `Ctrl+Z` then `Enter` (Windows) to finish

---

## 📖 Examples

### Example 1: Review a PDF Paper

```bash
python main.py

# Select mode: 2 (Paper Review Mode)
# Input method: 1 (Load from file)
# File path: my_research_paper.pdf
```

**Output:**
- Literature review analysis
- Methodology assessment
- Results evaluation
- Citation quality check
- Comprehensive academic review with readiness score

### Example 2: Improve Paper Sections

```bash
python main.py

# Select mode: 1 (Writing/Improving Mode)
# Input method: 2 (Paste text)
# Paste your methodology section
# Ctrl+D to finish
```

**Output:**
- Specific feedback on each section
- Actionable improvement suggestions
- Missing elements identification

---

## 📂 Project Structure

```
research_paper_assistant/
│
├── agents/                      # AI Agent implementations
│   ├── __init__.py
│   ├── literature_agent.py     # Literature review analysis
│   ├── methodology_agent.py    # Methodology evaluation
│   ├── results_agent.py        # Results analysis
│   ├── citation_agent.py       # Citation validation
│   └── reviewer_agent.py       # Comprehensive review
│
├── workflows/                   # LangGraph workflows
│   ├── __init__.py
│   ├── writing_workflow.py     # Writing mode workflow
│   └── review_workflow.py      # Review mode workflow
│
├── prompts/                     # Academic reviewer prompts
│   ├── literature_prompt.txt
│   ├── methodology_prompt.txt
│   ├── results_prompt.txt
│   ├── citation_prompt.txt
│   └── reviewer_prompt.txt
│
├── loaders/                     # Document loaders
│   ├── __init__.py
│   └── pdf_loader.py           # PDF text extraction
│
├── config/                      # Configuration management
│   ├── __init__.py
│   └── settings.py             # Pydantic settings
│
├── main.py                      # Main entry point
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment template
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

---

## 🔧 Configuration

### Environment Variables

Edit `.env` file to configure:

```env
# Google Gemini API Configuration
GOOGLE_API_KEY=your_gemini_api_key_here

# Model Configuration
MODEL_NAME=gemini-2.0-flash-exp
TEMPERATURE=0.3
MAX_OUTPUT_TOKENS=8192
```

### Model Settings

- **Model**: Gemini 2.5 Flash (gemini-2.0-flash-exp)
- **Temperature**: 0.3 (deterministic, academic tone)
- **Max Tokens**: 8192
- **Tone**: Formal academic reviewer

---

## 📊 Output Format

### Review Mode Output

```
📋 ANALYSIS RESULTS
================================================================================

📚 LITERATURE REVIEW ANALYSIS
────────────────────────────────────────────────────────────────────────────
**LITERATURE REVIEW STRENGTHS:**
- Comprehensive coverage of recent advances...

**LITERATURE REVIEW WEAKNESSES:**
- Missing key foundational papers...

**MISSING AREAS:**
- Recent work on XYZ methodology...

🔬 METHODOLOGY ANALYSIS
────────────────────────────────────────────────────────────────────────────
**METHODOLOGY STRENGTHS:**
- Clear experimental design...

**REPRODUCIBILITY CONCERNS:**
- Hyperparameters not fully specified...

📊 RESULTS ANALYSIS
────────────────────────────────────────────────────────────────────────────
**RESULTS STRENGTHS:**
- Strong baseline comparisons...

**MISSING EXPERIMENTS:**
- Ablation study on component X...

📖 CITATION ANALYSIS
────────────────────────────────────────────────────────────────────────────
**CITATION ISSUES:**
- Inconsistent citation format...

🎯 COMPREHENSIVE ACADEMIC REVIEW
================================================================================
**READINESS SCORE:** 72/100

**REJECTION RISK:** Medium

**FINAL VERDICT:** Major Revision

**ACTIONABLE RECOMMENDATIONS:**
1. Add missing baseline comparisons
2. Clarify methodology section
3. Fix citation formatting
...
```

---

## 🛠️ Development

### Adding New Agents

1. Create new agent file in `agents/`
2. Implement agent class with `analyze()` method
3. Add prompt template in `prompts/`
4. Update workflows to include new agent

### Customizing Prompts

Edit prompt files in `prompts/` directory to customize agent behavior:
- Use formal academic language
- Specify evaluation criteria
- Define output format

---

## ⚠️ Important Constraints

✅ **The system ensures:**
- No fake references or hallucinated papers
- Academic reviewer tone only
- No rewriting unless explicitly requested in Writing Mode
- Deterministic output with controlled temperature
- Evidence-based feedback only

---

## 🎯 Use Cases

### ✅ Perfect For:
- Pre-submission paper evaluation
- Identifying potential reviewer concerns
- Improving paper clarity and quality
- Citation and formatting checks
- Methodology validation
- Results analysis

### ❌ Not Suitable For:
- Generating paper content from scratch
- Creating fake citations
- Replacing human review entirely
- Subject matter expertise validation

---

## 📝 Requirements

See `requirements.txt` for complete dependency list:

```
langchain==0.3.10
langchain-google-genai==2.0.6
langgraph==0.2.59
google-generativeai==0.8.3
pypdf==5.1.0
pymupdf==1.24.14
python-dotenv==1.0.1
pydantic==2.10.4
pydantic-settings==2.7.0
```

---

## 🤝 Contributing

This is a portfolio/research-grade project. Contributions welcome:

1. Fork the repository
2. Create feature branch
3. Implement changes
4. Add tests if applicable
5. Submit pull request

---

## 📄 License

This project is provided as-is for educational and research purposes.

---

## 🙏 Acknowledgments

- **LangChain** - Framework for LLM applications
- **LangGraph** - State machine for agent workflows
- **Google Gemini** - Powerful language model
- **PyMuPDF** - PDF text extraction

---

## 📞 Support

For issues, questions, or feedback:
- Create an issue in the repository
- Check existing documentation
- Review prompt templates for customization

---

## 🚀 Roadmap

Future enhancements:
- [ ] Support for DOCX files
- [ ] Multi-language support
- [ ] Plagiarism detection integration
- [ ] Citation recommendation system
- [ ] Visual chart/figure analysis
- [ ] LaTeX output formatting
- [ ] Batch processing mode
- [ ] Web interface

---

## ⭐ Quality Standards

This project meets:
- ✅ Portfolio-level code quality
- ✅ Research-grade architecture
- ✅ Interview-ready implementation
- ✅ Conference-submission safe output
- ✅ Production-ready error handling
- ✅ Modular and extensible design

---

**Built with ❤️ for the academic research community**
