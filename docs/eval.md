# Evaluation Criteria & Rubric (eval.md)

This document provides a phase-by-phase evaluation checklist to test and verify the LLM-Powered File System Assistant codebase. Each phase has specific criteria that should be fulfilled, standardized strictly on **Google Gemini** as the selected LLM provider.

---

## Phase 1: Environment & Project Setup

### Evaluation Focus
Verifies that the workspace is correctly set up, structured, and can be initialized seamlessly on any platform.

### Checklist
- [ ] **Directory Layout**: Project structure matches the proposed architecture in the implementation plan exactly.
- [ ] **Dependency Check**: `requirements.txt` exists and lists `google-genai`, `pypdf`, `python-docx`, and `python-dotenv`.
- [ ] **Environment Security**: Sensitive keys are loaded from `.env` using `python-dotenv`. An `.env.example` is present, and `.env` is listed in `.gitignore`.

### How to Test
1. Clone the project.
2. Run installation:
   ```bash
   pip install -r requirements.txt
   ```
3. Ensure no dependency resolution errors occur.

---

## Phase 2: Core File System Tools (`fs_tools.py`)

### Evaluation Focus
Assesses the correctness, robust parsing capabilities, and error handling of core files manipulation functions.

### Evaluation Criteria (60% of Total Grade)

#### 1. `list_files`
- [ ] Returns a list of dictionaries.
- [ ] Correctly filters by extension (e.g. `.pdf`, `.txt`, `.docx`).
- [ ] Provides valid file metadata (size in bytes/KB, modified date, and exact filename).
- [ ] Normalizes search extensions (case-insensitivity support for `.PDF` vs `.pdf`).

#### 2. `read_file`
- [ ] Successfully extracts clean, indexable text from standard `.txt` files.
- [ ] Accurately parses `.pdf` files without losing word structure (paragraphs, headers).
- [ ] Parses `.docx` tables and paragraphs cleanly.
- [ ] **Error Handling**: Gracefully handles non-existent paths, permission locks, or corrupted formats without throwing unhandled exceptions.

#### 3. `write_file`
- [ ] Creates parent directories recursively if target directory does not exist.
- [ ] Safely writes string payloads to the file.
- [ ] Returns status dict `{"status": "success", "filepath": "..."}` or descriptive error payloads.

#### 4. `search_in_file`
- [ ] Correctly finds matching occurrences of a keyword.
- [ ] Search matches are case-insensitive.
- [ ] Context surrounding the match (at least 1-2 lines or surrounding words) is returned with line indices.
- [ ] Handled robustly if file is empty or does not exist.

### How to Test
Execute the standalone test suite:
```powershell
python -m unittest test_fs_tools.py
```
*(All assertions must pass cleanly).*

---

## Phase 3: Sample Resume Data Generation

### Checklist
- [ ] **Quantity**: Contains 5 to 10 unique, realistic dummy resumes.
- [ ] **Format Diversity**: Includes a healthy mix of formats: at least 2 `.pdf` files, 2 `.docx` files, and 1 `.txt` file.
- [ ] **Content Variety**: Resume content features clear differentiators (e.g., Python expertise, frontend skills, project management keywords) to verify searching and matching logic.

---

## Phase 4: Gemini Orchestration & Function Calling (`llm_file_assistant.py`)

### Evaluation Focus
Validates the tool calling orchestration, user instruction parsing, and conversational feedback logic using the new `google-genai` SDK and the `gemini-2.5-flash` model.

### Evaluation Criteria (40% of Total Grade)
- [ ] **Tool Definitions**: Type hints and docstrings are clearly defined so Gemini extracts schemas automatically.
- [ ] **Dynamic Orchestration**: The LLM reliably decides when to run a tool, executes it via automatic function calling, receives tool return values, and leverages those results to construct the final response.
- [ ] **Session Loop**: Interactive CLI environment stays active between prompts.
- [ ] **Visual Feedback**: The command line outputs a visual indicator (e.g., `[Tool Invocation] calling read_file("resumes/resume_aarav_sharma.pdf")`) so assessors can trace function execution transparently.

### How to Test
1. Set up the environment API keys inside `.env`.
2. Launch the assistant:
   ```bash
   python llm_file_assistant.py
   ```
3. Input queries of varying complexity and observe tool logs:
   - *Query 1*: "List all the files inside resumes folder." (Expected: Runs `list_files`)
   - *Query 2*: "Search for Python developers." (Expected: Runs `list_files` followed by `search_in_file` / `read_file`)
   - *Query 3*: "Summarize resumes/resume_aarav_sharma.pdf and save it to documents/john_summary.txt." (Expected: Runs `read_file` followed by `write_file`)

---

## Phase 5: Documentation & Demo Video

### Checklist
- [ ] **README.md**: Includes detailed installation commands, step-by-step setup guides, and sample queries.
- [ ] **Code Quality**: Functions have descriptive docstrings, type annotations, and comments clarifying logical loops.
- [ ] **Demo Video**: A clear, 2-3 minute video showcasing the assistant running, answering queries, calling tools in real-time, and resolving errors gracefully.
