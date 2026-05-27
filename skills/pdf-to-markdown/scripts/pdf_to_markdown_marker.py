"""
PDF to Markdown Converter - High Quality Method (Marker)
AI-powered conversion with superior formatting and OCR
Speed: ~20 minutes first run, ~5 min subsequent
Quality: Excellent for complex academic papers
Requires: pip install marker-pdf (downloads ~3GB models on first run)
"""

import os
import sys
from pathlib import Path

def convert_pdf_to_markdown(pdf_path: str, output_dir: str = None) -> str:
    """Convert a PDF to Markdown using Marker AI"""
    from marker.converters.pdf import PdfConverter
    from marker.models import create_model_dict
    
    pdf_path = Path(pdf_path)
    if output_dir is None:
        output_dir = pdf_path.parent / pdf_path.stem
    else:
        output_dir = Path(output_dir)
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"Loading models...")
    model_dict = create_model_dict()
    
    print(f"Converting {pdf_path.name}...")
    print("(First run downloads AI models, please wait...)")
    
    converter = PdfConverter(artifact_dict=model_dict)
    rendered = converter(str(pdf_path))
    
    md_path = output_dir / f"{pdf_path.stem}.md"
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(rendered.markdown)
    
    img_dir = output_dir / "images"
    img_dir.mkdir(exist_ok=True)
    
    for img_name, img_data in rendered.images.items():
        img_path = img_dir / img_name
        
        if hasattr(img_data, 'save'):
            img_data.save(str(img_path))
        else:
            with open(img_path, 'wb') as f:
                f.write(img_data)
        
        print(f"  Saved image: {img_name}")
    
    print(f"\nOutput: {md_path}")
    return str(md_path)

def batch_convert(folder_path: str, output_base: str = None):
    """Convert all PDFs in a folder"""
    folder = Path(folder_path)
    if output_base is None:
        output_base = folder.parent
    else:
        output_base = Path(output_base)
    
    pdfs = list(folder.glob('*.pdf'))
    print(f"Found {len(pdfs)} PDFs to convert\n")
    
    for pdf in pdfs:
        print("=" * 50)
        try:
            convert_pdf_to_markdown(str(pdf), str(output_base))
        except Exception as e:
            print(f"Error: {e}")
        print()

if __name__ == '__main__':
    if len(sys.argv) > 1:
        input_path = sys.argv[1]
        output_dir = sys.argv[2] if len(sys.argv) > 2 else None
        
        if Path(input_path).is_file():
            convert_pdf_to_markdown(input_path, output_dir)
        else:
            batch_convert(input_path, output_dir)
    else:
        print("PDF to Markdown Converter (Marker AI - High Quality)")
        print("Usage: python pdf_to_markdown_marker.py <pdf_file_or_folder> [output_dir]")
        print("\nNote: First run downloads ~3GB of AI models.")
