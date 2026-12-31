# PDF to Markdown MCP Tool

A simple FastMCP server that converts PDF files in a folder to properly formatted Markdown files.

## Features

- **Folder Processing**: Convert all PDFs in a target folder to Markdown
- **OCR Support**: Optional OCR for scanned/image PDFs using Tesseract
- **Proper Formatting**: Clean Markdown output with titles, page breaks, and metadata
- **Preview Mode**: List PDFs in a folder before conversion
- **Error Handling**: Graceful handling of corrupted or inaccessible files

## Installation

1. **Prerequisites**:

   ```bash
   # Install Tesseract for OCR support
   sudo apt install tesseract-ocr  # Ubuntu/Debian
   # or
   brew install tesseract         # macOS
   ```

2. **Install dependencies**:

   ```bash
   cd /home/danfmaia/_repos/_mcp/pdf-to-markdown-tool
   uv sync
   ```

3. **Add to MCP configuration** (`~/.cursor/mcp.json`):
   ```json
   {
     "mcpServers": {
       "pdf-converter": {
         "name": "PDF to Markdown Converter",
         "type": "command",
         "command": "/home/danfmaia/.local/bin/uv",
         "args": [
           "--directory",
           "/home/danfmaia/_repos/_mcp/pdf-to-markdown-tool",
           "run",
           "pdf_converter.py"
         ]
       }
     }
   }
   ```

## Usage

### Available MCP Tools

1. **`list_pdfs_in_folder`**: Preview PDFs in a folder

   - `folder_path`: Path to folder containing PDFs
   - Returns: List of found PDF files with sizes

2. **`convert_pdfs_to_markdown`**: Convert all PDFs to Markdown
   - `folder_path`: Source folder with PDF files
   - `output_folder` (optional): Custom output location (defaults to `{folder_name}_markdown` inside source folder)
   - `use_ocr` (optional): Enable OCR for scanned PDFs
   - Returns: Detailed conversion report

### Example Workflows

#### Preview PDFs

```
List all PDFs in ~/Documents/research/
```

#### Basic Conversion

```
Convert all PDFs in ~/Documents/research/ to Markdown
```

#### OCR Conversion

```
Convert all PDFs in ~/Documents/scanned/ to Markdown with OCR enabled
```

#### Custom Output

```
Convert PDFs from ~/Documents/pdfs/ and save Markdown files to ~/Documents/converted/
```

## Output Format

Converted Markdown files include:

- Document title (from filename)
- Conversion metadata
- Page-by-page content with clear headers
- Generation timestamp

## Dependencies

- **pdfplumber**: Primary PDF text extraction
- **pytesseract**: OCR functionality for scanned documents
- **pdf2image**: PDF to image conversion for OCR
- **FastMCP**: MCP server framework

## Created by

**Cod.1 (Coder Agent)**  
Mission: PDF Processor MCP Server Implementation  
Date: 2025-09-05
