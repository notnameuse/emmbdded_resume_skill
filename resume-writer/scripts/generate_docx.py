#!/usr/bin/env python3
"""
Generate a Word document for embedded software project experience.
Input: JSON via stdin or file argument.
Output: .docx file in workspace directory.
"""

import sys
import json
import os
import datetime
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Pt, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
except ImportError as e:
    print("ERROR: python-docx library is not installed.", file=sys.stderr)
    print("Please install it with: pip install python-docx", file=sys.stderr)
    sys.exit(1)

def set_font_yahei(paragraph, bold=False):
    """Set font to Microsoft YaHei, size 9 (小五)"""
    for run in paragraph.runs:
        run.font.name = 'Microsoft YaHei'
        run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
        run.font.size = Pt(9)
        if bold:
            run.font.bold = True

def add_heading(doc, text, level=1, bold=False):
    """Add a heading with YaHei font"""
    heading = doc.add_heading(text, level=level)
    set_font_yahei(heading, bold=bold)
    return heading

def add_paragraph(doc, text, bold=False):
    """Add a normal paragraph with YaHei font"""
    para = doc.add_paragraph(text)
    set_font_yahei(para, bold=bold)
    return para

def main():
    # Determine workspace directory (parent of this script's parent)
    script_dir = Path(__file__).parent
    workspace_dir = script_dir.parent.parent  # skills/resume-writer -> skills -> workspace
    # Actually, workspace is at /home/liu/.openclaw/workspace
    # We'll use current working directory as workspace
    workspace_dir = Path.cwd()
    
    # Read JSON input
    if len(sys.argv) > 1 and sys.argv[1] == '--help':
        print("Usage: python generate_docx.py [input.json]")
        print("If no file provided, reads JSON from stdin.")
        sys.exit(0)
    
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    else:
        # Read from stdin
        try:
            data = json.load(sys.stdin)
        except json.JSONDecodeError as e:
            print(f"ERROR: Invalid JSON input: {e}", file=sys.stderr)
            sys.exit(1)
    
    # Validate required fields
    required = ['project_name', 'tech_stack', 'project_intro', 'main_works', 'project_results']
    for field in required:
        if field not in data:
            print(f"ERROR: Missing required field '{field}' in JSON.", file=sys.stderr)
            sys.exit(1)
    
    # Create document
    doc = Document()
    
    # Set default font (affects normal text)
    style = doc.styles['Normal']
    style.font.name = 'Microsoft YaHei'
    style._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
    style.font.size = Pt(9)
    
    # Add project name as title
    title = add_heading(doc, data['project_name'], level=1, bold=True)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Add technology stack
    add_heading(doc, "技术栈", level=2)
    tech_para = add_paragraph(doc, data['tech_stack'], bold=True)
    
    # Add project introduction
    add_heading(doc, "项目简介", level=2)
    add_paragraph(doc, data['project_intro'])
    
    # Add main works
    add_heading(doc, "主要工作", level=2)
    for i, work in enumerate(data['main_works'], 1):
        # Each work as a paragraph with bullet point
        para = add_paragraph(doc, work)
        para.style = doc.styles['List Bullet']
    
    # Add project results
    add_heading(doc, "项目成果", level=2)
    for i, result in enumerate(data['project_results'], 1):
        para = add_paragraph(doc, result)
        para.style = doc.styles['List Bullet']
    
    # Save file with timestamp
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = ''.join(c if c.isalnum() else '_' for c in data['project_name'])[:30]
    filename = f"{safe_name}_{timestamp}.docx"
    filepath = workspace_dir / filename
    
    doc.save(str(filepath))
    
    # Output the file path for the caller
    print(json.dumps({
        "status": "success",
        "file_path": str(filepath),
        "filename": filename
    }))

if __name__ == '__main__':
    main()