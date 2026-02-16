# Quick Start Guide - Research Paper Assistant

## 🚀 Fast Setup (5 minutes)

### Step 1: Install Dependencies
```bash
cd research_paper_assistant
pip install -r requirements.txt
```

### Step 2: Configure API Key
```bash
# Copy example file
cp .env.example .env

# Edit .env with your favorite editor
# Add your Gemini API key:
# GOOGLE_API_KEY=your_key_here
```

Get your API key: https://aistudio.google.com/app/apikey

### Step 3: Run the System
```bash
python main.py
```

---

## 📝 Example Session

### Review Mode Example
```bash
$ python main.py

🎓 RESEARCH PAPER ASSISTANT
====================================

SELECT MODE:
  1️⃣  Writing/Improving Mode
  2️⃣  Paper Review Mode

Enter mode (1 or 2): 2

INPUT OPTIONS:
  1. Load from file (PDF, TXT, MD)
  2. Paste text directly

Select input method (1 or 2): 1

Enter file path: my_paper.pdf

📄 Loading document: my_paper.pdf
✅ Loaded 25430 characters

🔍 Starting Academic Review Workflow...
================================================================================

📚 Analyzing Literature Review...
🔬 Analyzing Methodology...
📊 Analyzing Results...
📖 Analyzing Citations...
👨‍🏫 Generating Academic Review Report...

================================================================================
✅ Academic Review Complete!

[Full detailed review output shown here]
```

---

## 🎯 Testing Without a PDF

### Option 1: Use Sample Text

Create a file `sample_paper.txt` with some paper content:

```txt
Title: Deep Learning for Image Classification

Abstract: This paper presents a novel approach to image classification...

Introduction: Computer vision has seen tremendous progress...

Related Work: Previous approaches to image classification include...

Methodology: We propose a convolutional neural network architecture...

Results: Our method achieves 95% accuracy on ImageNet dataset...

References:
[1] LeCun et al. (1998). Gradient-based learning...
```

Then run:
```bash
python main.py
# Select mode 2
# Select input 1
# Enter: sample_paper.txt
```

### Option 2: Paste Text Directly

```bash
python main.py
# Select mode 1 or 2
# Select input 2
# Paste your paper content
# Press Ctrl+D (Linux/Mac) or Ctrl+Z+Enter (Windows)
```

---

## ⚙️ Configuration Options

Edit `.env` to customize:

```env
# Use different model
MODEL_NAME=gemini-2.0-flash-exp

# Adjust creativity (0.0 = deterministic, 1.0 = creative)
TEMPERATURE=0.3

# Increase output length
MAX_OUTPUT_TOKENS=8192
```

---

## 🐛 Troubleshooting

### Error: "API Key not configured"
- Check that `.env` file exists
- Verify `GOOGLE_API_KEY` is set correctly
- Remove quotes around the API key

### Error: "File not found"
- Use absolute path: `C:\Users\...\paper.pdf`
- Or relative path: `./papers/paper.pdf`
- Check file extension (.pdf, .txt, .md)

### Error: "Module not found"
- Activate virtual environment
- Run: `pip install -r requirements.txt`

### PDF Loading Issues
- Ensure PDF is not encrypted
- Try converting to TXT first
- Check PDF is not corrupted

---

## 💡 Tips for Best Results

### Writing Mode (Mode 1)
- Provide substantial content (at least a few paragraphs)
- Include methodology, results, or literature sections
- More context = better feedback

### Review Mode (Mode 2)
- Use complete paper drafts
- Include all sections (intro, methods, results, references)
- Papers with 5+ pages work best

### Citation Analysis
- Include a references section
- Use consistent citation format
- In-text citations help the system validate

---

## 📊 Understanding the Output

### Readiness Score
- **90-100**: Ready for submission
- **70-89**: Minor revisions needed
- **50-69**: Major revisions needed
- **Below 50**: Significant rework required

### Rejection Risk
- **Low**: Paper is strong, minor issues only
- **Medium**: Some concerns that need addressing
- **High**: Major flaws that could cause rejection

### Review Sections
1. **Strengths** - What the paper does well
2. **Weaknesses** - Critical issues to fix
3. **Agent-Specific Feedback** - Detailed by area
4. **Actionable Recommendations** - Prioritized fixes

---

## 🎓 What Next?

1. **Review the feedback** - Read through all sections
2. **Prioritize fixes** - Start with "Major Weaknesses"
3. **Address concerns** - Update your paper
4. **Re-run analysis** - Check improvements
5. **Iterate** - Repeat until readiness score > 80

---

## 🤝 Need Help?

- Check [README.md](README.md) for full documentation
- Review sample prompts in `prompts/` folder
- Verify configuration in `.env` file
- Test with simple text first before PDFs

---

**Happy Writing! 🎓**
