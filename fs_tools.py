"""
Core File System Tools Module
----------------------------
This module provides high-performance, robust utility tools for managing and
searching documents, specifically tailored for resume analysis (PDF, DOCX, TXT).
These tools are designed to be exposed to an LLM via function calling.
"""

import os
import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional

# Third-party document parsing dependencies
from pypdf import PdfReader
import docx


def list_files(directory: str, extension: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    List all files in a directory, optionally filtered by file extension.

    Args:
        directory (str): Absolute or relative path to the directory to scan.
        extension (str, optional): File extension to filter by (e.g., '.pdf', '.txt', '.docx').
                                   Case-insensitive, leading dot is optional.

    Returns:
        List[Dict[str, Any]]: A list of dictionaries containing file metadata:
            - name (str): The filename.
            - size (str): The formatted file size (e.g., "12.4 KB" or "256 Bytes").
            - size_bytes (int): Raw file size in bytes.
            - modified_date (str): ISO-formatted last modified date (YYYY-MM-DD HH:MM:SS).
            - path (str): The full path to the file.

    Raises:
        FileNotFoundError: If the specified directory does not exist.
        NotADirectoryError: If the specified path is a file, not a directory.
        PermissionError: If there are insufficient permissions to access the directory.
    """
    dir_path = Path(directory)
    
    if not dir_path.exists():
        raise FileNotFoundError(f"The directory '{directory}' does not exist.")
    if not dir_path.is_dir():
        raise NotADirectoryError(f"The path '{directory}' is a file, not a directory.")

    files_metadata = []

    # Clean the input extension filter
    clean_ext = None
    if extension:
        clean_ext = extension.lower()
        if not clean_ext.startswith('.'):
            clean_ext = '.' + clean_ext

    try:
        # Traverse the directory
        for entry in os.scandir(dir_path):
            if entry.is_file():
                filename = entry.name
                
                # Ignore hidden system files
                if filename.startswith('.'):
                    continue

                # Filter by extension if specified
                file_ext = Path(filename).suffix.lower()
                if clean_ext and file_ext != clean_ext:
                    continue

                try:
                    stat_info = entry.stat()
                    raw_size = stat_info.st_size
                    
                    # Human-readable size formatting
                    if raw_size < 1024:
                        formatted_size = f"{raw_size} Bytes"
                    elif raw_size < 1024 * 1024:
                        formatted_size = f"{raw_size / 1024:.2f} KB"
                    else:
                        formatted_size = f"{raw_size / (1024 * 1024):.2f} MB"

                    # Format last modified time
                    mod_time = datetime.datetime.fromtimestamp(stat_info.st_mtime)
                    formatted_date = mod_time.strftime("%Y-%m-%d %H:%M:%S")

                    files_metadata.append({
                        "name": filename,
                        "size": formatted_size,
                        "size_bytes": raw_size,
                        "modified_date": formatted_date,
                        "path": os.path.abspath(entry.path)
                    })
                except OSError:
                    # Skip files that raise stat errors (e.g., broken symlinks or permission locks)
                    continue
    except PermissionError as e:
        raise PermissionError(f"Permission denied accessing directory '{directory}': {e}")

    return files_metadata


def read_file(filepath: str) -> Dict[str, Any]:
    """
    Read text and metadata from resume files (.pdf, .docx, .txt) with robust error handling.

    Args:
        filepath (str): Path to the resume file.

    Returns:
        Dict[str, Any]]: A structured response containing:
            - status (str): "success" or "error"
            - content (str): Extracted text content (if successful)
            - metadata (dict): Dictionary of file details (name, size_bytes, modified_date, extension)
            - error_type (str, optional): Class of error encountered (if status is error)
            - message (str, optional): Explanatory error message (if status is error)
    """
    path = Path(filepath)
    
    # 1. Gracefully handle basic file existence and locks
    if not path.exists():
        return {
            "status": "error",
            "error_type": "FileNotFoundError",
            "message": f"The file '{filepath}' does not exist."
        }
    if not path.is_file():
        return {
            "status": "error",
            "error_type": "NotAFileError",
            "message": f"The path '{filepath}' is a directory or special system resource, not a regular file."
        }

    # Fetch file stats for metadata
    try:
        stat_info = path.stat()
        raw_size = stat_info.st_size
        mod_time = datetime.datetime.fromtimestamp(stat_info.st_mtime)
        formatted_date = mod_time.strftime("%Y-%m-%d %H:%M:%S")
        metadata = {
            "name": path.name,
            "size_bytes": raw_size,
            "modified_date": formatted_date,
            "extension": path.suffix.lower()
        }
    except Exception as e:
        return {
            "status": "error",
            "error_type": type(e).__name__,
            "message": f"Failed to retrieve file metadata: {str(e)}"
        }

    # 2. Extract contents based on file extensions
    ext = path.suffix.lower()
    content = ""

    try:
        if ext == ".txt":
            # Read text with fallback encoding (UTF-8 first, then Latin-1)
            try:
                with open(path, "r", encoding="utf-8") as f:
                    content = f.read()
            except UnicodeDecodeError:
                with open(path, "r", encoding="latin-1") as f:
                    content = f.read()

        elif ext == ".pdf":
            # PDF parsing using pypdf
            reader = PdfReader(path)
            pages_text = []
            for i, page in enumerate(reader.pages):
                page_text = page.extract_text()
                if page_text:
                    pages_text.append(page_text)
            content = "\n\n--- Page Break ---\n\n".join(pages_text)

        elif ext == ".docx":
            # Word document parsing including paragraphs and table contents
            doc = docx.Document(path)
            content_parts = []
            
            # Extract standard paragraphs
            for p in doc.paragraphs:
                if p.text.strip():
                    content_parts.append(p.text)
            
            # Extract table cells (with grid alignment visual markers)
            for t_idx, table in enumerate(doc.tables):
                content_parts.append(f"\n--- [Table {t_idx + 1}] ---")
                for row in table.rows:
                    row_text = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                    if row_text:
                        content_parts.append(" | ".join(row_text))
                        
            content = "\n".join(content_parts)

        else:
            return {
                "status": "error",
                "error_type": "UnsupportedFormatError",
                "message": f"Unsupported file format '{ext}'. Only '.txt', '.pdf', and '.docx' are supported."
            }

        return {
            "status": "success",
            "content": content,
            "metadata": metadata
        }

    except Exception as e:
        return {
            "status": "error",
            "error_type": type(e).__name__,
            "message": f"An error occurred while parsing the file content: {str(e)}"
        }


def write_file(filepath: str, content: str) -> Dict[str, Any]:
    """
    Write content string to a file. Automatically creates any parent directories if missing.

    Args:
        filepath (str): Target path to write.
        content (str): Text content payload to write.

    Returns:
        Dict[str, Any]: Structured dict indicating "success" or "error" status.
    """
    try:
        path = Path(filepath)
        
        # Safe directory path creation
        parent_dir = path.parent
        if parent_dir:
            parent_dir.mkdir(parents=True, exist_ok=True)

        # Write out content using safe UTF-8 encoding
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

        return {
            "status": "success",
            "filepath": os.path.abspath(filepath),
            "size_written_bytes": len(content.encode('utf-8'))
        }
    except Exception as e:
        return {
            "status": "error",
            "error_type": type(e).__name__,
            "message": f"Failed to write file '{filepath}': {str(e)}"
        }


def search_in_file(filepath: str, keyword: str) -> Dict[str, Any]:
    """
    Search for keywords inside file contents (case-insensitive) and return matches with context.

    Args:
        filepath (str): Target file to search.
        keyword (str): Search keyword.

    Returns:
        Dict[str, Any]: Structured results containing:
            - status (str): "success" or "error"
            - matches_count (int): Total matches found.
            - matches (list): List of matching records:
                - line_number (int): 1-based index where keyword appears.
                - text (str): The matching line/sentence with surrounding context.
    """
    if not keyword:
        return {
            "status": "error",
            "error_type": "ValueError",
            "message": "Search keyword cannot be empty."
        }

    # Use the robust read_file internally
    read_res = read_file(filepath)
    if read_res["status"] == "error":
        return read_res

    content = read_res["content"]
    lines = content.splitlines()
    matches = []
    lower_keyword = keyword.lower()

    for idx, line in enumerate(lines):
        if lower_keyword in line.lower():
            # Extract line context safely, stripping heavy spaces
            cleaned_line = line.strip()
            # If line is extremely long, truncate around the match to keep context readable
            if len(cleaned_line) > 200:
                match_pos = cleaned_line.lower().find(lower_keyword)
                start = max(0, match_pos - 80)
                end = min(len(cleaned_line), match_pos + len(lower_keyword) + 80)
                prefix = "... " if start > 0 else ""
                suffix = " ..." if end < len(cleaned_line) else ""
                cleaned_line = f"{prefix}{cleaned_line[start:end]}{suffix}"

            matches.append({
                "line_number": idx + 1,
                "text": cleaned_line
            })

    return {
        "status": "success",
        "filepath": os.path.abspath(filepath),
        "keyword": keyword,
        "matches_count": len(matches),
        "matches": matches
    }
