import markdown
from bs4 import BeautifulSoup
from docx import Document
import os

md_text = """# Title
This is a paragraph.
- List item 1
- List item 2"""

html = markdown.markdown(md_text)
print(f"DEBUG: HTML Content:\n{html}")

soup = BeautifulSoup(html, 'html.parser')
print(f"DEBUG: Soup elements:")
for element in soup:
    print(f" - Name: {element.name}, Text: {element.get_text()!r}")

from converter import convert_md_to_docx
convert_md_to_docx(md_text, "debug.docx")

doc = Document("debug.docx")
print("DEBUG: Docx paragraphs:")
for p in doc.paragraphs:
    print(f" - {p.text!r}")
