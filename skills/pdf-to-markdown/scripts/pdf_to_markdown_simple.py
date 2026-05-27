"""
PDF to Markdown Converter - Fast Method (PyMuPDF)
Converts PDFs to Markdown with embedded image references
Speed: ~5 seconds per PDF
Quality: Good for digital PDFs
"""

import os
import sys
from pathlib import Path
import fitz

def convert_pdf_to_markdown(pdf_path: str, output_dir: str = None) -> str:
    """Convert a PDF to Markdown with embedded images"""
    import fitz
    
    pdf_path = Path(pdf_path)
    if output_dir is None:
        output_dir = pdf_path.parent / pdf_path.stem
    else:
        output_dir = Path(output_dir)
    
    output_dir.mkdir(parents=True, exist_ok=True)
    img_dir = output_dir / "images"
    img_dir.mkdir(exist_ok=True)
    
    print(f"Converting {pdf_path.name}...")
    
    doc = fitz.open(str(pdf_path))
    md_lines = []
    img_count = 0
    
    for page_num, page in enumerate(doc, 1):
        md_lines.append(f"\n\n## Page {page_num}\n\n")
        
        blocks = page.get_text("blocks")
        blocks.sort(key=lambda b: (round(b[1] / 20) * 20, b[0]))
        
        for block in blocks:
            if block[4].strip():
                text = block[4].strip()
                
                if text.startswith("REVIEW SUMMARY") or text.startswith("RESEARCH ARTICLE"):
                    md_lines.append(f"### {text}\n\n")
                elif text.startswith("Fig"):
                    md_lines.append(f"\n*Figure: {text}*\n\n")
                elif text.startswith("Table"):
                    md_lines.append(f"\n*Table: {text}*\n\n")
                elif "doi.org" in text or text.startswith("https"):
                    continue
                else:
                    text = text.replace("• ", "- ")
                    md_lines.append(f"{text}\n\n")
        
        image_list = page.get_images(full=True)
        for img_index, img in enumerate(image_list):
            xref = img[0]
            base_image = doc.extract_image(xref)
            image_bytes = base_image['image']
            image_ext = base_image['ext']
            
            img_name = f"page{page_num}_fig{img_index+1}.{image_ext}"
            img_path = img_dir / img_name
            
            with open(img_path, 'wb') as f:
                f.write(image_bytes)
            
            md_lines.append(f"\n![{img_name}](images/{img_name})\n\n")
            img_count += 1
            print(f"  Extracted: {img_name}")
    
    md_path = output_dir / f"{pdf_path.stem}.md"
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(''.join(md_lines))
    
    doc.close()
    print(f"\nOutput: {md_path}")
    print(f"Images: {img_count}")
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
        print("PDF to Markdown Converter (PyMuPDF - Fast)")
        print("Usage: python pdf_to_markdown_simple.py <pdf_file_or_folder> [output_dir]")
