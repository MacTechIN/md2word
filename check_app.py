import unittest
import os
from converter import convert_md_to_docx
from docx import Document

if __name__ == "__main__":
    md_content = "# Title\nThis is a paragraph.\n- List item 1\n- List item 2"
    output_file = "check_output.docx"
    
    if os.path.exists(output_file):
        os.remove(output_file)
        
    convert_md_to_docx(md_content, output_file)
    
    if os.path.exists(output_file):
        doc = Document(output_file)
        full_text = [p.text for p in doc.paragraphs]
        with open("test_result.txt", "w", encoding="utf-8") as f:
            f.write(str(full_text))
    else:
        with open("test_result.txt", "w", encoding="utf-8") as f:
            f.write("File not found")
