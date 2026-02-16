# Architecture Documentation

## 🏗️ System Design

### Overview
The Research Paper Assistant is a multi-agent system built on LangGraph state machines, where specialized AI agents analyze different aspects of research papers and a reviewer agent synthesizes their feedback.

---

## 🧩 Core Components

### 1. Agents Layer (`agents/`)

Each agent is a specialized LangChain chain wrapping Gemini 2.5 Flash:

```python
Agent = Prompt Template + LLM + Output Parser
```

#### Agent Architecture
```
┌─────────────────────────────────────────┐
│           Agent Structure               │
├─────────────────────────────────────────┤
│                                         │
│  1. Load System Prompt (from prompts/) │
│           ↓                             │
│  2. Create Prompt Template              │
│           ↓                             │
│  3. Initialize ChatGoogleGenerativeAI   │
│           ↓                             │
│  4. Build Chain:                        │
│      Input → Prompt → LLM → Parser     │
│           ↓                             │
│  5. Return Structured Feedback          │
│                                         │
└─────────────────────────────────────────┘
```

#### Agent Responsibilities

| Agent | Input | Output | Key Evaluation Criteria |
|-------|-------|--------|------------------------|
| **Literature Agent** | Paper content | Literature analysis | Coverage, gaps, citation quality |
| **Methodology Agent** | Paper content | Methodology analysis | Clarity, reproducibility, soundness |
| **Results Agent** | Paper content | Results analysis | Claims vs evidence, completeness |
| **Citation Agent** | Paper content | Citation analysis | Format, accuracy, completeness |
| **Reviewer Agent** | Paper + all feedback | Comprehensive review | Overall quality, readiness score |

---

### 2. Workflows Layer (`workflows/`)

Built on LangGraph StateGraph for orchestrating agent execution.

#### State Management

```python
class ReviewState(TypedDict):
    paper_content: str          # Input paper
    literature_feedback: str    # Agent outputs
    methodology_feedback: str
    results_feedback: str
    citation_feedback: str
    final_review: str          # Final synthesis
```

#### Workflow Execution Flow

```
┌────────────────────────────────────────────────────┐
│                 REVIEW WORKFLOW                     │
├────────────────────────────────────────────────────┤
│                                                     │
│  [START] → State Initialization                    │
│              ↓                                      │
│  [NODE: literature] → Literature Agent             │
│              ↓                                      │
│  [NODE: methodology] → Methodology Agent           │
│              ↓                                      │
│  [NODE: results] → Results Agent                   │
│              ↓                                      │
│  [NODE: citation] → Citation Agent                 │
│              ↓                                      │
│  [NODE: reviewer] → Reviewer Agent                 │
│              ↓                                      │
│  [END] → Return Final State                        │
│                                                     │
└────────────────────────────────────────────────────┘
```

#### Writing Workflow (with Conditional Logic)

```python
def should_continue(state: WritingState) -> str:
    """Conditional routing based on readiness score."""
    if state["iteration"] >= state["max_iterations"]:
        return "end"
    
    # Parse readiness score from review
    score = extract_readiness_score(state["final_review"])
    
    if score < 70:
        return "continue"  # Loop back for revision
    else:
        return "end"
```

---

### 3. Configuration Layer (`config/`)

Uses Pydantic Settings for type-safe configuration management.

```python
┌─────────────────────────────────────────┐
│      Configuration Hierarchy            │
├─────────────────────────────────────────┤
│                                         │
│  1. .env file (environment variables)   │
│           ↓                             │
│  2. Pydantic Settings (validation)      │
│           ↓                             │
│  3. Global settings instance            │
│           ↓                             │
│  4. Accessed by agents & workflows      │
│                                         │
└─────────────────────────────────────────┘
```

**Key Settings:**
- `google_api_key`: Gemini API authentication
- `model_name`: Model selection (gemini-2.0-flash-exp)
- `temperature`: Response randomness (0.3 for deterministic)
- `max_output_tokens`: Output length limit (8192)

---

### 4. Loaders Layer (`loaders/`)

Document processing utilities for multiple formats.

```python
┌─────────────────────────────────────────┐
│         Document Loading Flow           │
├─────────────────────────────────────────┤
│                                         │
│  File Input (PDF/TXT/MD)                │
│           ↓                             │
│  Format Detection (by extension)        │
│           ↓                             │
│  PDF: PyMuPDF (fitz)                   │
│  TXT/MD: UTF-8 text reader             │
│           ↓                             │
│  Text Extraction & Cleaning             │
│           ↓                             │
│  Return: str (full document text)       │
│                                         │
└─────────────────────────────────────────┘
```

---

### 5. Prompts Layer (`prompts/`)

Academic reviewer prompts designed for rigorous evaluation.

**Prompt Engineering Principles:**
1. **Clear Role Definition**: "You are an expert academic reviewer..."
2. **Structured Output**: Defined sections (strengths, weaknesses, etc.)
3. **Evaluation Criteria**: Specific aspects to assess
4. **Constraints**: No hallucination, academic tone only
5. **Examples**: Format demonstrations

---

## 🔄 Data Flow

### Complete System Flow

```
┌─────────────┐
│    User     │
└──────┬──────┘
       │
       ▼
┌─────────────────────┐
│   main.py           │
│  (Entry Point)      │
└──────┬──────────────┘
       │
       ├─────────────────────────────────────┐
       │                                     │
       ▼                                     ▼
┌──────────────┐                    ┌──────────────┐
│ PDF Loader   │                    │ Text Input   │
└──────┬───────┘                    └──────┬───────┘
       │                                    │
       └────────────┬───────────────────────┘
                    │
                    ▼
       ┌────────────────────────┐
       │   Workflow Selection   │
       │  (Writing / Review)    │
       └──────────┬─────────────┘
                  │
                  ▼
       ┌──────────────────────┐
       │   StateGraph         │
       │   Execution          │
       └──────────┬───────────┘
                  │
       ┌──────────┼──────────┐
       │          │          │
       ▼          ▼          ▼
  ┌────────┐ ┌────────┐ ┌────────┐
  │ Agent  │ │ Agent  │ │ Agent  │
  │   1    │ │   2    │ │  ...   │
  └───┬────┘ └───┬────┘ └───┬────┘
      │          │          │
      └──────────┼──────────┘
                 │
                 ▼
       ┌─────────────────┐
       │  State Updated  │
       │  with Feedback  │
       └────────┬────────┘
                │
                ▼
       ┌─────────────────┐
       │ Reviewer Agent  │
       │  (Synthesis)    │
       └────────┬────────┘
                │
                ▼
       ┌─────────────────┐
       │ Format Output   │
       │ Display Results │
       └────────┬────────┘
                │
                ▼
       ┌─────────────────┐
       │  Optional Save  │
       │    to File      │
       └─────────────────┘
```

---

## 🎯 Design Decisions

### Why LangGraph?
- **State Management**: Explicit state handling for multi-agent systems
- **Conditional Routing**: Support for revision loops
- **Modularity**: Easy to add/remove agents
- **Debugging**: Clear execution flow

### Why Gemini 2.5 Flash?
- **Speed**: Fast response times for interactive use
- **Context Window**: 1M tokens for long papers
- **Quality**: Strong instruction following
- **Cost-Effective**: Good balance of performance and cost

### Why Separate Agents?
- **Modularity**: Each agent focuses on one aspect
- **Reusability**: Agents can be used independently
- **Clarity**: Clear separation of concerns
- **Extensibility**: Easy to add new agents

### Temperature = 0.3?
- **Consistency**: Deterministic academic feedback
- **Reliability**: Reduces hallucination risk
- **Professionalism**: Formal academic tone
- **Reproducibility**: Similar results on re-runs

---

## 🔌 Extension Points

### Adding a New Agent

1. **Create Agent File** (`agents/new_agent.py`):
```python
class NewAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(...)
        self.prompt = PromptTemplate(...)
        self.chain = self.prompt | self.llm | StrOutputParser()
    
    def analyze(self, content: str) -> str:
        return self.chain.invoke(content)
```

2. **Create Prompt** (`prompts/new_prompt.txt`):
```
You are an expert in [domain]...
[Evaluation criteria]
[Output format]
```

3. **Update Workflow** (`workflows/review_workflow.py`):
```python
def new_agent_node(state: ReviewState) -> ReviewState:
    agent = create_new_agent()
    feedback = agent.analyze(state["paper_content"])
    state["new_feedback"] = feedback
    return state

# Add node to graph
workflow.add_node("new_agent", new_agent_node)
workflow.add_edge("previous_agent", "new_agent")
```

4. **Update Reviewer Agent** to include new feedback in synthesis.

---

## 📊 Performance Considerations

### Optimization Strategies

1. **Parallel Agent Execution** (Future):
   - Currently sequential for clarity
   - Can parallelize independent agents
   - Use LangGraph parallel edges

2. **Caching**:
   - Cache agent responses for iterations
   - Avoid re-analyzing unchanged content

3. **Chunking** (for very long papers):
   - Split into sections
   - Process sections independently
   - Merge results

4. **Streaming** (Future):
   - Stream LLM responses
   - Show progress in real-time
   - Better user experience

---

## 🔒 Security & Best Practices

### API Key Management
- ✅ Stored in `.env` (not in code)
- ✅ `.env` in `.gitignore`
- ✅ Validated at startup
- ✅ Never logged or displayed

### Input Validation
- ✅ File existence checks
- ✅ File type validation
- ✅ Content length limits (implicit via token limits)
- ✅ Error handling for malformed files

### Error Handling
- ✅ Try-catch in all agent calls
- ✅ Graceful degradation
- ✅ User-friendly error messages
- ✅ Verbose mode for debugging

---

## 📈 Scalability

### Current Limits
- Single paper processing
- Sequential agent execution
- Local execution only

### Future Scaling Options
1. **Batch Processing**: Multiple papers
2. **Parallel Execution**: Concurrent agent calls
3. **Distributed**: Cloud deployment
4. **Caching Layer**: Redis for response caching
5. **Queue System**: Celery for job management
6. **Web Interface**: FastAPI + React frontend

---

## 🧪 Testing Strategy

### Unit Tests (Recommended)
```python
# tests/test_agents.py
def test_literature_agent():
    agent = create_literature_agent()
    result = agent.analyze(sample_paper)
    assert "STRENGTHS" in result
    assert "WEAKNESSES" in result
```

### Integration Tests
```python
# tests/test_workflows.py
def test_review_workflow():
    result = run_review_workflow(sample_paper)
    assert result["final_review"]
    assert result["literature_feedback"]
```

### End-to-End Tests
- Test with real papers
- Validate output format
- Check readiness scores

---

## 📝 Code Quality Standards

### Style Guide
- PEP 8 compliance
- Type hints for public functions
- Docstrings for all classes/methods
- Clear variable names

### Documentation
- README for overview
- QUICKSTART for setup
- ARCHITECTURE for design
- Inline comments for complex logic

### Version Control
- Semantic versioning (1.0.0)
- Meaningful commit messages
- Feature branches
- Pull request reviews

---

**Architecture Version: 1.0.0**  
**Last Updated: December 2025**
