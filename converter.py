import markdown
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from bs4 import BeautifulSoup
import os

def convert_md_to_docx(md_text, output_path):
    """
    Converts Markdown text to a Word document (.docx).
    
    Args:
        md_text (str): The Markdown text to convert.
        output_path (str): The path to save the generated .docx file.
        
    Returns:
        bool: True if successful, False otherwise.
    """
    try:
        # Convert Markdown to HTML
        html = markdown.markdown(md_text)
        
        # Parse HTML
        soup = BeautifulSoup(html, 'html.parser')
        
        # Create a new Word document
        doc = Document()
        
        # Set default font to Malgun Gothic for Korean support
        style = doc.styles['Normal']
        font = style.font
        font.name = 'Malgun Gothic'
        font.size = Pt(11)
        # This is strictly required for East Asian fonts in Word
        font._element.rPr.rFonts.set(qn('w:eastAsia'), 'Malgun Gothic')
        
        # Simple HTML to Docx mapping
        # This is a basic implementation. For complex styles, more logic is needed.
        for element in soup:
            if element.name is None:
                continue
            
            if element.name == 'h1':
                doc.add_heading(element.get_text(), level=1)
            elif element.name == 'h2':
                doc.add_heading(element.get_text(), level=2)
            elif element.name == 'h3':
                doc.add_heading(element.get_text(), level=3)
            elif element.name == 'p':
                doc.add_paragraph(element.get_text())
            elif element.name == 'ul':
                for li in element.find_all('li'):
                    doc.add_paragraph(li.get_text(), style='List Bullet')
            elif element.name == 'ol':
                for li in element.find_all('li'):
                    doc.add_paragraph(li.get_text(), style='List Number')
            # Add more tags as needed
            
        doc.save(output_path)
        return True
    except Exception as e:
        print(f"Error converting: {e}")
        return False

if __name__ == "__main__":
    # Test
    sample_md = "# Hello\n\nThis is a test.\n\n- Item 1\n- Item 2"
    convert_md_to_docx(sample_md, "test.docx")
    print("Conversion finished.")
