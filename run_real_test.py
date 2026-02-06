from converter import convert_md_to_docx
from docx import Document
import os

def test_real_md():
    input_file = "sample.md"
    output_file = "sample_output.docx"
    
    # Read sample markdown
    with open(input_file, "r", encoding="utf-8") as f:
        md_content = f.read()
        
    print(f"--- Input Markdown ---\n{md_content}\n----------------------")
    
    # Convert
    if convert_md_to_docx(md_content, output_file):
        print(f"\nSuccessfully converted to {output_file}")
        
        # Verify by reading back
        doc = Document(output_file)
        print("\n--- Output Docx Content ---")
        for p in doc.paragraphs:
            print(p.text)
        print("---------------------------")
    else:
        print("Conversion failed.")

if __name__ == "__main__":
    test_real_md()
