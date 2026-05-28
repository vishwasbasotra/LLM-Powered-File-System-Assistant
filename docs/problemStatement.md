# Problem Statement: LLM-Powered File System Assistant

## Brief & Objectives

The goal of this assignment is to build a smart, LLM-powered File System Assistant that can interact with resumes and documents in a local directory using programmatically defined tools. This project bridges local file manipulation with the cognitive capabilities of Large Language Models via function calling/tool use.

### Learning Objectives
* **Understand LLM function calling / tool use**: Learn how to declare functions as tools to an LLM, allowing it to decide when and how to call them.
* **Implement structured tool interfaces**: Write robust, predictable Python functions with clear inputs and structured outputs.
* **Handle file I/O operations programmatically**: Read, parse, search, and write various file types (TXT, PDF, DOCX).
* **Parse and validate documents**: Extract clean text and metadata from structured documents.

---

## Assignment Requirements

The assignment is divided into two primary parts: **Core File System Tools** and **LLM Integration**.

### Part A: Core File System Tools (60%)
Create a Python module named `fs_tools.py` containing the following tools:

#### 1. `read_file(filepath: str) -> dict`
* **Functionality**: Read resume files in different formats: `.pdf`, `.txt`, and `.docx`.
* **Output**: Return a structured response (dictionary) containing the extracted text content and file metadata (e.g., file type, size).
* **Robustness**: Handle errors gracefully (e.g., file not found, permission errors, corrupted formats) and return an informative error status instead of crashing.

#### 2. `list_files(directory: str, extension: str = None) -> list`
* **Functionality**: List all files in the specified directory.
* **Filtering**: Allow optional filtering by file extension (e.g., only `.pdf` or only `.txt`).
* **Output**: Return a list of dictionaries, where each dictionary contains file metadata:
  * File name
  * File size
  * Modified date

#### 3. `write_file(filepath: str, content: str) -> dict`
* **Functionality**: Write a string of content to a specified file path.
* **Path Handling**: Create any parent directories if they do not already exist.
* **Output**: Return a success or failure status message.

#### 4. `search_in_file(filepath: str, keyword: str) -> dict`
* **Functionality**: Search for specific keywords inside the content of a file.
* **Output**: Return match occurrences along with context (the surrounding line or block of text).
* **Detail**: Perform a case-insensitive search.

---

### Part B: LLM Integration (40%)
Create a Python script/application named `llm_file_assistant.py`:

* **Function Calling**: Integrate the tools defined in `fs_tools.py` with a Large Language Model (e.g., OpenAI, Anthropic, Google Gemini, or an open-source model through Ollama).
* **Natural Language UI**: The LLM should be able to receive natural language commands from a user and dynamically decide which tools to execute to fulfill the request.
* **Example Queries**:
  * *"Read all resumes in the resumes folder"*
  * *"Find resumes mentioning Python experience"*
  * *"Create a summary file for resume_john_doe.pdf"*

---

## Submission Guidelines

### Deliverables
1. **Source Code**: Well-documented implementation of `fs_tools.py` and `llm_file_assistant.py`.
2. **Dependencies**: A `requirements.txt` file listing all required Python libraries (e.g., `openai`, `pypdf`, `python-docx`, etc.).
3. **Sample Data**: A folder containing **5-10 dummy resume files** (mix of `.txt`, `.pdf`, and `.docx` files) for testing purposes.
4. **README.md**: Clear instructions on how to set up, install dependencies, configure environment variables/API keys, and run the assistant.
5. **Demo Video**: A short screen recording (2-3 minutes) demonstrating the tool calling and system interactions in real-time.
