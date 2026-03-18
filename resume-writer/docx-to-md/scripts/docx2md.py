#!/usr/bin/env python3
"""
DOCX to Markdown Converter
Convert Word documents to Markdown format with proper handling of:
- Headings and text formatting
- Code blocks and comments
- Tables
- Images (inline base64)
"""

import sys
import os

def convert_docx_to_md(docx_path, output_path=None):
    """
    Convert a DOCX file to Markdown using mammoth.
    
    Args:
        docx_path: Path to the input .docx file
        output_path: Optional path for output .md file (default: same name with .md extension)
    
    Returns:
        tuple: (success: bool, message: str)
    """
    import subprocess
    
    # Generate output path if not provided
    if output_path is None:
        base, _ = os.path.splitext(docx_path)
        output_path = f"{base}.md"
    
    # Run mammoth conversion
    cmd = [
        "mammoth",
        docx_path,
        output_path,
        "--output-format=markdown"
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode != 0:
            # Check if it's just a warning (like tblPrEx)
            if "Unrecognised element" in result.stderr or "warning" in result.stderr.lower():
                # Conversion succeeded with warnings
                pass
            else:
                return False, f"Conversion failed: {result.stderr}"
        
        # Post-process: remove unnecessary backslashes
        cleanup_backslashes(output_path)
        
        return True, f"Successfully converted to: {output_path}"
        
    except FileNotFoundError:
        return False, "mammoth not found. Install with: npm install -g mammoth"
    except Exception as e:
        return False, f"Error: {str(e)}"


def cleanup_backslashes(md_path):
    """
    Remove unnecessary backslashes from Markdown file.
    Mammoth sometimes escapes characters like . + ( ) etc.
    """
    try:
        with open(md_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove backslashes before common punctuation
        # that don't need escaping in Markdown
        content = content.replace('\\.', '.')
        content = content.replace('\\+', '+')
        content = content.replace('\\(', '(')
        content = content.replace('\\)', ')')
        content = content.replace('\\[', '[')
        content = content.replace('\\]', ']')
        content = content.replace('\\{', '{')
        content = content.replace('\\}', '}')
        content = content.replace('\\_', '_')
        content = content.replace('\\*', '*')
        content = content.replace('\\`', '`')
        content = content.replace('\\<', '<')
        content = content.replace('\\>', '>')
        content = content.replace('\\#', '#')
        content = content.replace('\\-', '-')
        
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write(content)
            
    except Exception as e:
        print(f"Warning: Could not cleanup backslashes: {e}", file=sys.stderr)


def main():
    if len(sys.argv) < 2:
        print("Usage: docx2md.py <input.docx> [output.md]")
        print("  input.docx  - Path to the Word document")
        print("  output.md   - Optional output path (default: same name with .md)")
        sys.exit(1)
    
    docx_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    if not os.path.exists(docx_path):
        print(f"Error: File not found: {docx_path}")
        sys.exit(1)
    
    success, message = convert_docx_to_md(docx_path, output_path)
    print(message)
    
    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main()
