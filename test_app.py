import unittest
import os
from converter import convert_md_to_docx
from docx import Document

class TestConverter(unittest.TestCase):
    def setUp(self):
        self.md_content = """# Title
This is a paragraph.
- List item 1
- List item 2"""
        self.output_file = "test_output.docx"
        
    def tearDown(self):
        if os.path.exists(self.output_file):
            os.remove(self.output_file)
            
    def test_conversion(self):
        result = convert_md_to_docx(self.md_content, self.output_file)
        self.assertTrue(result)
        self.assertTrue(os.path.exists(self.output_file))
        
        # Verify content
        doc = Document(self.output_file)
        full_text = []
        for para in doc.paragraphs:
            full_text.append(para.text)
        print(f"DEBUG: Full text in docx: {full_text}")
        
        self.assertIn("Title", full_text)
        self.assertIn("This is a paragraph.", full_text)
        self.assertIn("List item 1", full_text)

if __name__ == '__main__':
    unittest.main()
