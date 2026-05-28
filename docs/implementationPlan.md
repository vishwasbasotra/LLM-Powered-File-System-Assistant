# Implementation Plan: LLM-Powered File System Assistant

This implementation plan outlines the phase-wise construction of the LLM-powered File System Assistant, using **Google Gemini** as the selected LLM provider via the new `google-genai` SDK.

---

## Technical Context & Decisions

> [!IMPORTANT]
> **LLM Provider: Google Gemini**
> Based on user selection, this project is standardized strictly on **Google Gemini** as the primary LLM provider. It uses the modern `google-genai` SDK and the `gemini-2.5-flash` model.
>
> **API Configuration**
> The system reads `GEMINI_API_KEY` from a `.env` file in the project root.
>
> **Document Processing Libraries**
> We use `pypdf` for parsing PDF resumes and `python-docx` for Word resumes. These are lightweight, reliable Python-native packages requiring no external system binaries.

---

## Proposed Project Structure

We maintain a clean, modular structure in the project directory:
```
LLM-Powered File System Assistant/
├── docs/
│   ├── problemStatement.md
│   ├── implementationPlan.md      <-- This plan (Standardized on Gemini)
│   ├── edgecase.md                # Gemini-focused edge cases
│   └── eval.md                    # Gemini-focused evaluation criteria
├── resumes/                        # Sample resumes folder
│   ├── resume_aarav_sharma.pdf
│   ├── resume_priya_patel.docx
│   └── ...
├── fs_tools.py                     # Core file system operations module
├── llm_file_assistant.py           # LLM tool calling agent (Gemini SDK)
├── requirements.txt                # Project dependencies (google-genai)
├── .env                            # Local configuration (Ignored by Git)
├── .env.example                    # Template for GEMINI_API_KEY
└── README.md                       # Documentation and usage guide
```

---

## Implementation Phases

### Phase 1: Environment & Project Setup
Establish the Python environment, standard directory layouts, and dependencies:
* `requirements.txt`: Defines `google-genai`, `pypdf`, `python-docx`, and `python-dotenv`.
* `.env.example`: Standardized template asking for `GEMINI_API_KEY`.

### Phase 2: Core File System Tools (`fs_tools.py`)
Implement standalone, robust Python functions designed with clean interfaces and comprehensive error handling:
* `list_files(directory, extension)`
* `read_file(filepath)`
* `write_file(filepath, content)`
* `search_in_file(filepath, keyword)`

### Phase 3: Sample Resume Data Generation
Use `generate_sample_resumes.py` to compile mock candidate resumes (PDF, DOCX, TXT formats) for testing.

### Phase 4: Gemini Function Calling Integration (`llm_file_assistant.py`)
Integrate local tools with Gemini's reasoning engine:
* Pass Python functions directly as tools to Gemini.
* Set up standard CLI loop utilizing `client.chats.create(...)` which automatically runs the underlying tool wrappers in the background.
* Display beautiful, real-time color-coded tracing statements (`[Tool Invocation] ...`) in the terminal.

### Phase 5: Documentation
Provide the setup and execution commands in `README.md`.

---

## Verification Plan

### Automated/Unit Tests
Run automated unit tests on core tools:
```powershell
python -m unittest test_fs_tools.py
```

### Manual Verification
Launch the assistant shell and run sample queries:
1. *"List files in resumes folder"* (Triggers `list_files`)
2. *"Who has Python experience?"* (Triggers `list_files` & `search_in_file`)
3. *"Summarize resumes/resume_aarav_sharma.pdf and save to summaries/aarav_summary.txt"* (Triggers `read_file` & `write_file`)
