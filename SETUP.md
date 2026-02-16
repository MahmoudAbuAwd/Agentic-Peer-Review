# 🚀 Setup Instructions

## Step 1: Install Python Dependencies

Open a terminal in the `research_paper_assistant` directory and run:

```bash
pip install -r requirements.txt
```

This will install:
- LangChain (0.3.10)
- LangGraph (0.2.59)
- LangChain Google GenAI (2.0.6)
- Google Generative AI (0.8.3)
- PyMuPDF (1.24.14) for PDF processing
- Pydantic (2.10.4) for configuration
- Python-dotenv (1.0.1) for environment variables

---

## Step 2: Get Google Gemini API Key

1. Visit: https://aistudio.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key

---

## Step 3: Configure Environment

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit the `.env` file and add your API key:
   ```env
   GOOGLE_API_KEY=your_actual_api_key_here
   MODEL_NAME=gemini-2.0-flash-exp
   TEMPERATURE=0.3
   MAX_OUTPUT_TOKENS=8192
   ```

3. Save the file

---

## Step 4: Verify Installation

Run the verification script:

```bash
python verify_setup.py
```

This will check:
- ✅ All dependencies are installed
- ✅ Project structure is complete
- ✅ API key is configured
- ✅ Agents can be imported
- ✅ Workflows are working

If all checks pass, you're ready to go! 🎉

---

## Step 5: Run the System

Start the application:

```bash
python main.py
```

You'll see:

```
🎓 RESEARCH PAPER ASSISTANT
AI-Powered Academic Paper Writing & Review System
Powered by LangChain, LangGraph & Gemini 2.5 Flash
================================================================================

✅ Configuration validated successfully

SELECT MODE:
  1️⃣  Writing/Improving Mode - Improve paper sections and drafts
  2️⃣  Paper Review Mode - Analyze complete research paper

Enter mode (1 or 2):
```

---

## Quick Test

Try the included sample paper:

```bash
python main.py
# Select mode: 2 (Paper Review Mode)
# Select input: 1 (Load from file)
# Enter: sample_paper.txt
```

The system will analyze the sample paper and provide comprehensive feedback.

---

## Troubleshooting

### Error: "No module named 'langchain'"
**Solution:** Run `pip install -r requirements.txt`

### Error: "API key not configured"
**Solution:** 
1. Check `.env` file exists
2. Verify `GOOGLE_API_KEY=your_key` (no quotes)
3. Get key from https://aistudio.google.com/app/apikey

### Error: "File not found"
**Solution:**
- Use absolute path: `C:\Users\...\paper.pdf`
- Or relative: `./papers/paper.pdf`
- Check file extension (.pdf, .txt, .md)

### PDF won't load
**Solution:**
- Ensure PDF is not password-protected
- Try converting to .txt first
- Check PDF is not corrupted

### Import errors after installation
**Solution:**
1. Create virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # Linux/Mac
   ```
2. Reinstall dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## Next Steps

1. ✅ **Read QUICKSTART.md** - Usage examples and tips
2. ✅ **Read ARCHITECTURE.md** - System design details
3. ✅ **Try sample_paper.txt** - Test with provided example
4. ✅ **Analyze your paper** - Upload your research paper

---

## System Requirements

- **Python:** 3.9 or higher
- **OS:** Windows, Linux, or macOS
- **RAM:** 4GB minimum (8GB recommended)
- **Internet:** Required for Gemini API calls
- **API Key:** Free Google Gemini API key

---

## Support

- 📖 **Documentation:** README.md, QUICKSTART.md, ARCHITECTURE.md
- 🧪 **Verification:** Run `python verify_setup.py`
- 📧 **Sample:** Test with `sample_paper.txt`
- 🔧 **Debug:** Set `VERBOSE=true` in `.env`

---

**Installation Complete! 🎓**

You now have a production-ready AI research paper assistant!
