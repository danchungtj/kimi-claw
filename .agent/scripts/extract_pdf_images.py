"""
BioNinja PDF Image Extractor
Extracts all embedded images from downloaded PDFs and organizes them by topic.
Uses PyMuPDF (fitz) for high-quality image extraction.
"""

import fitz  # PyMuPDF
from pathlib import Path
import sys
from PIL import Image
import io

# Configuration
PDF_DIR = Path("scraped-bioninja/topic-notes-pdfs")
OUTPUT_DIR = Path("IB-Biology-Syllabus/images")
MIN_IMAGE_SIZE = 10000  # Skip tiny images (< 10KB)

# Topic folders
TOPICS = [
    "biomolecules",
    "cells",
    "metabolism",
    "genetics",
    "heredity",
    "equilibrium",
    "body-systems",
    "plant-systems",
    "biodiversity",
    "nutrition",
    "ecology",
    "human-impacts"
]


def create_output_directories():
    """Create output directories for each topic."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for topic in TOPICS:
        (OUTPUT_DIR / topic).mkdir(exist_ok=True)
    print(f"✓ Created output directories in: {OUTPUT_DIR}")


def extract_images_from_pdf(pdf_path, output_folder):
    """Extract all images from a single PDF file."""
    images_extracted = 0
    
    try:
        # Open PDF
        pdf_document = fitz.open(pdf_path)
        pdf_name = pdf_path.stem  # Get filename without extension
        
        # Iterate through pages
        for page_num in range(len(pdf_document)):
            page = pdf_document[page_num]
            image_list = page.get_images(full=True)
            
            # Extract each image
            for img_index, img in enumerate(image_list):
                xref = img[0]  # Image reference number
                
                try:
                    # Extract image data
                    base_image = pdf_document.extract_image(xref)
                    image_bytes = base_image["image"]
                    image_ext = base_image["ext"]
                    
                    # Skip tiny images (likely icons or decorations)
                    if len(image_bytes) < MIN_IMAGE_SIZE:
                        continue
                    
                    # Create filename
                    image_filename = f"{pdf_name}_p{page_num + 1}_img{img_index + 1}.{image_ext}"
                    image_path = output_folder / image_filename
                    
                    # Save image
                    with open(image_path, "wb") as img_file:
                        img_file.write(image_bytes)
                    
                    images_extracted += 1
                    
                except Exception as e:
                    print(f"    ⚠️  Error extracting image {img_index} from page {page_num + 1}: {e}")
                    continue
        
        pdf_document.close()
        return images_extracted
        
    except Exception as e:
        print(f"    ✗ Error processing PDF: {e}")
        return 0


def main():
    """Main extraction orchestrator."""
    print("=" * 70)
    print("BioNinja PDF Image Extractor")
    print("=" * 70)
    
    # Check if PyMuPDF is installed
    try:
        import fitz
    except ImportError:
        print("\n✗ PyMuPDF (fitz) not installed!")
        print("\nTo install, run:")
        print("  pip install PyMuPDF")
        sys.exit(1)
    
    # Setup
    create_output_directories()
    
    # Process each topic
    total_pdfs = 0
    total_images = 0
    
    print(f"\n📥 Processing PDFs from: {PDF_DIR}")
    print("-" * 70)
    
    for topic in TOPICS:
        topic_dir = PDF_DIR / topic
        output_folder = OUTPUT_DIR / topic
        
        if not topic_dir.exists():
            print(f"\n⊙ {topic.replace('-', ' ').title()}: No PDFs found")
            continue
        
        # Get all PDFs in topic folder
        pdf_files = list(topic_dir.glob("*.pdf"))
        
        if not pdf_files:
            print(f"\n⊙ {topic.replace('-', ' ').title()}: No PDFs found")
            continue
        
        print(f"\n📂 {topic.replace('-', ' ').title()} ({len(pdf_files)} PDFs)")
        
        topic_images = 0
        for pdf_file in sorted(pdf_files):
            print(f"  Processing: {pdf_file.name}...", end=" ")
            
            images_count = extract_images_from_pdf(pdf_file, output_folder)
            topic_images += images_count
            total_pdfs += 1
            
            if images_count > 0:
                print(f"✓ {images_count} images")
            else:
                print("⊙ No images")
        
        total_images += topic_images
        print(f"  → Total for {topic}: {topic_images} images")
    
    # Summary
    print("\n" + "=" * 70)
    print("📊 Extraction Summary")
    print("=" * 70)
    print(f"✓ PDFs processed: {total_pdfs}")
    print(f"✓ Images extracted: {total_images}")
    print(f"📁 Output directory: {OUTPUT_DIR.absolute()}")
    
    # List images by topic
    print("\n📂 Images by Topic:")
    for topic in TOPICS:
        topic_dir = OUTPUT_DIR / topic
        if topic_dir.exists():
            image_count = len(list(topic_dir.glob("*.*")))
            if image_count > 0:
                print(f"  {topic.replace('-', ' ').title()}: {image_count} images")
    
    print("\n✅ Image extraction complete!")


if __name__ == "__main__":
    main()
