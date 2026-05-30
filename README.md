# Groq-Powered File System Assistant 🤖📂

A smart, AI-driven assistant that integrates the Groq API with local system file tools. This application allows the high-performance Llama-3.3 model to dynamically call tools to scan directories, parse resumes (in PDF, DOCX, and TXT formats), perform case-insensitive keyword searches, and write summary files back to disk.

---

## Key Features

* **Multi-Format Parsing**: Standalone, robust extraction of text and metadata from `.pdf`, `.docx`, and `.txt` documents. Includes table extraction for Word documents.
* **Native Groq Tool Calling**: Standardized strictly on the **Groq API** using the official `groq` SDK and the state-of-the-art `llama-3.3-70b-versatile` model.
* **Real-time Colorized Logging**: Transparent CLI traces indicating precisely *when* and *how* the LLM decides to call local tools, showing parameters and returned values.
* **Comprehensive Test Coverage**: Included standalone unittest suite verifying all core file operations across edge cases (corrupt files, empty values, extension types, etc.).
* **Automatic Resume Generator**: Includes a helper script utilizing `reportlab` and `python-docx` to compile pristine `.pdf`, `.docx`, and `.txt` mock documents in seconds.

---

## Directory Architecture

```
LLM-Powered File System Assistant/
├── docs/
│   ├── problemStatement.md       # Target assignment guidelines
│   ├── implementationPlan.md     # Development roadmap & phases (Groq)
│   ├── edgecase.md               # Analysis of code boundaries (Groq)
│   └── eval.md                   # Grading rubrics and checklist (Groq)
├── resumes/                      # Auto-generated target resume files
│   ├── resume_aarav_sharma.pdf
│   ├── resume_priya_patel.docx
│   ├── resume_rajesh_kumar.txt
│   └── ...
├── fs_tools.py                   # Core file system operations module
├── llm_file_assistant.py         # Groq function-calling orchestrator (CLI Shell)
├── generate_sample_resumes.py    # Auto-generates mock PDF/DOCX/TXT files
├── requirements.txt              # Production dependency file
├── .env                          # Local configuration containing GROQ_API_KEY
├── .env.example                  # Template configuration key
└── README.md                     # This documentation (Groq-focused)
```

---

## Quickstart Setup

### 1. Prerequisites
Ensure you have **Python 3.10+** active on your system PATH.

### 2. Install Dependencies
Clone/navigate to the project directory and install the necessary dependencies:
```bash
pip install -r requirements.txt
```

### 3. Generate Mock Resumes
Run the compiler script to create 5 distinct, well-structured, and realistic candidate resumes inside a new `./resumes/` folder:
```bash
python generate_sample_resumes.py
```
This generates:
* `resume_aarav_sharma.pdf` (Senior Software Engineer — Python, FastAPI, React)
* `resume_priya_patel.docx` (Lead Data Scientist — Python, ML, SQL, Pandas)
* `resume_rajesh_kumar.txt` (Technical Project Manager — Scrum, Jira, Agile)
* `resume_ananya_sen.pdf` (Frontend Developer — JavaScript, Tailwind, Figma)
* `resume_amit_singh.docx` (Systems Administrator — Linux, Bash, Ansible)

### 4. Configure Environment Secrets
Create a `.env` file in the root directory and supply your Groq API key:
```bash
# Obtain your key from Groq Console: https://console.groq.com/
GROQ_API_KEY=gsk_YourGroqApiKeyHere
GROQ_MODEL=llama-3.3-70b-versatile

# The directory containing resume files to manage (defaults to './resumes')
RESUMES_DIR=./resumes
```

---

## Running the Code

### 1. Verify Core Tools (Automated Unit Tests)
Run the automated test suite to ensure the file parsers, directory listings, nested writing, and search parameters work flawlessly on your system:
```bash
python -m unittest test_fs_tools.py
```
*All 13 test assertions should print `OK`.*

### 2. Start the AI Assistant
Launch the interactive shell terminal session:
```bash
python llm_file_assistant.py
```

---

## Sample Interactivity Traces

Once inside the CLI shell, you can type natural language instructions. You will see color-coded visual indicator blocks like `[Tool Invocation]` whenever the assistant determines a tool is needed.

### Example A: Listing & Directory Scanning
* **Prompt**: `"List all files inside the resumes folder"`
* **Action**: Assistant triggers `list_files(directory="./resumes")`.
* **Output**: Renders the complete file list including filenames, readable size formats, and last modified timestamps.

### Example B: Multi-Step Analysis & Keyword Searching
* **Prompt**: `"Which candidates have Python experience and what are their specific backgrounds?"`
* **Action**:
  1. Assistant lists the folder.
  2. Assistant triggers `search_in_file` (or `read_file`) across the resumes matching the keyword `"Python"`.
  3. Assistant digests the data and prints a neat summary table of Aarav Sharma (Software Engineer) and Priya Patel (Lead Data Scientist).

### Example C: Summary Creation & Disk Writing
* **Prompt**: `"Read resume_aarav_sharma.pdf, summarize it, and save the summary to a new file inside summaries/aarav_summary.txt"`
* **Action**:
  1. Assistant calls `read_file("./resumes/resume_aarav_sharma.pdf")`.
  2. Assistant synthesizes a summary of Aarav's expertise.
  3. Assistant executes `write_file("./summaries/aarav_summary.txt", content="...")`.
  4. Assistant informs you that the file has been successfully written on disk!

---

## How Tool Calling / Function Calling Works

Behind the scenes, function calling acts as a feedback loop between the Llama-3.3 model and the local environment:

```
┌─────────────────┐       1. Send Prompt & Tools Schemas       ┌──────────────────┐
│                 │ ─────────────────────────────────────────> │                  │
│                 │                                            │                  │
│                 │       2. Request Tool Call (Name & Args)   │   Llama-3.3      │
│                 │ <───────────────────────────────────────── │   Model (Groq)   │
│  Orchestrator   │                                            │                  │
│  (Python CLI)   │       3. Send Tool Executed Result         │                  │
│                 │ ─────────────────────────────────────────> │                  │
│                 │                                            └──────────────────┘
└─────────────────┘                                                      │
         │                                                               │
         │ Execute Local Function                                        │ 4. Formulate Final
         ▼                                                               ▼    Natural Answer
┌──────────────────┐                                           ┌──────────────────┐
│  fs_tools.py     │                                           │  User's Terminal │
│  (Read/Write/etc)│                                           │  (Answer Output) │
└──────────────────┘                                           └──────────────────┘
```

1. **Schema Declaration**: The schemas are declared inside `llm_file_assistant.py` and passed to Groq as tool function objects.
2. **Groq Decision**: Llama-3.3 reads the user's natural prompt and decides if a tool is needed. If yes, it pauses text generation and outputs a structured **tool request object** containing the function name and arguments (e.g. `{"filepath": "./resumes/resume_aarav_sharma.pdf"}`).
3. **Execution**: Our local orchestrator loop catches this request, logs the tool call in yellow, executes the wrapper tool, feeds the returned dictionary back to Groq, and receives the final synthesized text response.
