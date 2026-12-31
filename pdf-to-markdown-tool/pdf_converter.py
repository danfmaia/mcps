"""
FastMCP PDF to Markdown Converter
Simple MCP server that converts all PDFs in a folder to properly formatted Markdown files.

Created by: Cod.1 (Coder Agent)
Date: 2025-09-05
Mission: PDF Processor MCP Server Implementation (msg030 from Com.3)
"""

import os
from pathlib import Path
from typing import List
import pdfplumber
import pytesseract
from pdf2image import convert_from_path

from mcp.server.fastmcp import FastMCP


# Create FastMCP server
mcp = FastMCP("PDF to Markdown Converter")


def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract text from PDF using pdfplumber."""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            text_content = []
            for page_num, page in enumerate(pdf.pages, 1):
                text = page.extract_text()
                if text:
                    text_content.append(f"## Page {page_num}\n\n{text}\n")
                else:
                    text_content.append(
                        f"## Page {page_num}\n\n*[No text content extracted]*\n")

            return "\n".join(text_content)
    except Exception as e:
        return f"Error extracting text: {str(e)}"


def extract_text_with_ocr(pdf_path: str) -> str:
    """Extract text using OCR for scanned PDFs."""
    try:
        # Convert PDF to images
        images = convert_from_path(pdf_path, dpi=300)
        text_content = []

        for page_num, image in enumerate(images, 1):
            try:
                # OCR each page
                text = pytesseract.image_to_string(image)
                if text.strip():
                    text_content.append(f"## Page {page_num}\n\n{text}\n")
                else:
                    text_content.append(
                        f"## Page {page_num}\n\n*[No text detected via OCR]*\n")
            except Exception as e:
                text_content.append(
                    f"## Page {page_num}\n\n*[OCR Error: {str(e)}]*\n")

        return "\n".join(text_content)
    except Exception as e:
        return f"Error with OCR processing: {str(e)}"


def format_as_markdown(title: str, content: str) -> str:
    """Format extracted content as proper Markdown."""
    formatted = f"# {title}\n\n"
    formatted += f"*Converted from PDF by PDF-to-Markdown MCP Tool*\n\n"
    formatted += "---\n\n"
    formatted += content
    formatted += "\n\n---\n\n"
    formatted += f"*Generated on: {os.popen('date').read().strip()}*"
    return formatted


@mcp.tool()
def convert_pdfs_to_markdown(folder_path: str, output_folder: str = None, use_ocr: bool = False) -> str:
    """
    Convert all PDF files in a folder to properly formatted Markdown files.

    Args:
        folder_path: Path to folder containing PDF files
        output_folder: Optional output folder (default: creates 'markdown_output' subfolder)
        use_ocr: Whether to use OCR for scanned PDFs (default: False)

    Returns:
        Status report of conversion process
    """

    # Resolve paths
    source_path = Path(folder_path).expanduser().resolve()
    if not source_path.exists():
        return f"Error: Folder does not exist: {folder_path}"

    if not source_path.is_dir():
        return f"Error: Path is not a directory: {folder_path}"

    # Set output folder - default to subfolder inside target directory
    if output_folder:
        output_path = Path(output_folder).expanduser().resolve()
    else:
        # Create output folder inside the target folder
        folder_name = source_path.name
        output_path = source_path / f"{folder_name}_markdown"

    # Create output directory
    output_path.mkdir(parents=True, exist_ok=True)

    # Find all PDF files
    pdf_files = list(source_path.glob("*.pdf"))
    if not pdf_files:
        return f"No PDF files found in: {folder_path}"

    # Process each PDF
    results = []
    success_count = 0

    for pdf_file in pdf_files:
        try:
            # Determine output filename
            markdown_filename = pdf_file.stem + ".md"
            output_file = output_path / markdown_filename

            # Extract text (with or without OCR)
            if use_ocr:
                content = extract_text_with_ocr(str(pdf_file))
            else:
                content = extract_text_from_pdf(str(pdf_file))

            # Format as Markdown
            title = pdf_file.stem.replace('_', ' ').replace('-', ' ').title()
            formatted_content = format_as_markdown(title, content)

            # Write to file
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(formatted_content)

            results.append(f"✓ {pdf_file.name} → {markdown_filename}")
            success_count += 1

        except Exception as e:
            results.append(f"✗ {pdf_file.name} → Error: {str(e)}")

    # Generate report
    report = f"PDF to Markdown Conversion Report\n"
    report += f"===============================\n\n"
    report += f"Source Folder: {source_path}\n"
    report += f"Output Folder: {output_path}\n"
    report += f"OCR Mode: {'Enabled' if use_ocr else 'Disabled'}\n\n"
    report += f"Files Processed: {len(pdf_files)} PDFs\n"
    report += f"Successful Conversions: {success_count}\n"
    report += f"Errors: {len(pdf_files) - success_count}\n\n"
    report += "Conversion Details:\n"
    report += "==================\n"

    for result in results:
        report += f"{result}\n"

    return report


@mcp.tool()
def list_pdfs_in_folder(folder_path: str) -> str:
    """
    List all PDF files in a folder for preview before conversion.

    Args:
        folder_path: Path to folder to scan for PDF files

    Returns:
        List of PDF files found
    """

    source_path = Path(folder_path).expanduser().resolve()
    if not source_path.exists():
        return f"Error: Folder does not exist: {folder_path}"

    if not source_path.is_dir():
        return f"Error: Path is not a directory: {folder_path}"

    pdf_files = list(source_path.glob("*.pdf"))

    if not pdf_files:
        return f"No PDF files found in: {folder_path}"

    report = f"PDF Files in {folder_path}\n"
    report += f"={'=' * len(f'PDF Files in {folder_path}')}\n\n"
    report += f"Found {len(pdf_files)} PDF files:\n\n"

    for i, pdf_file in enumerate(pdf_files, 1):
        file_size = pdf_file.stat().st_size
        size_mb = file_size / (1024 * 1024)
        report += f"{i:2d}. {pdf_file.name} ({size_mb:.1f} MB)\n"

    return report


if __name__ == "__main__":
    # Run the MCP server
    mcp.run()
