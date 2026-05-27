---
name: PDF to Markdown
description: Convert PDF documents to Markdown format with embedded images. Use for extracting content from academic papers, research documents, or any PDF for further processing or publishing.
---

# PDF to Markdown Skill

> **CRITICAL**: This skill converts PDFs to Markdown for research, content extraction, and publishing workflows.

## When to Use This Skill

Use this skill when you need to:
- Extract text from academic PDFs for research
- Convert papers to Markdown for content management
- Extract figures and images from scientific papers
- Process multiple PDFs for batch analysis
- Prepare PDFs for AI/LLM processing (RAG pipelines)

## Quick Reference

| Method | Speed | Quality | Best For |
|--------|-------|---------|----------|
| **PyMuPDF** | ~5 sec | ⭐⭐⭐ | Digital PDFs, quick extraction |
| **Marker** | ~20 min | ⭐⭐⭐⭐⭐ | Complex papers, academic, OCR |

## Method 1: Fast (PyMuPDF)

For most digital PDFs, use PyMuPDF for speed:

```bash
python skills/pdf-to-markdown/scripts/pdf_to_markdown_simple.py "path/to/paper.pdf"
```

**Output structure:**
```
paper.pdf
├── paper.md           # Markdown with image references
└── images/            # Extracted figures
    ├── page1_fig1.png
    └── page2_fig1.jpeg
```

**Dependencies:**
```bash
pip install pymupdf
```

## Method 2: High Quality (Marker)

For AI-enhanced conversion with superior formatting:

```bash
python skills/pdf-to-markdown/scripts/pdf_to_markdown_marker.py "path/to/paper.pdf"
```

**Output structure:**
```
paper.pdf
├── paper.md            # AI-enhanced Markdown
├── images/             # High-quality figures
│   └── _page_0_Figure_1.jpeg
└── metadata.json       # Document metadata
```

**Dependencies:**
```bash
pip install marker-pdf
```

> **Note**: Marker downloads AI models (~3GB) on first run. Subsequent runs are faster.

## Decision Guide

```
Is PDF digital (text selectable)?
├── YES → 
│   ├── Simple layout (article, report)?
│   │   └── Use PyMuPDF (fast)
│   └── Complex layout (academic paper)?
│       └── Use Marker (high quality)
└── NO (scanned/image) → Use Marker (OCR included)
```

## Batch Processing

Convert all PDFs in a folder:

```bash
# Fast method
python skills/pdf-to-markdown/scripts/pdf_to_markdown_simple.py "path/to/pdfs/"

# High quality method
python skills/pdf-to-markdown/scripts/pdf_to_markdown_marker.py "path/to/pdfs/"
```

## Scripts Available

| Script | Purpose | Speed |
|--------|---------|-------|
| `pdf_to_markdown_simple.py` | Fast extraction with PyMuPDF | ~5 sec |
| `pdf_to_markdown_marker.py` | AI-enhanced with Marker | ~20 min |
| `pdf_extractor.py` | Multi-format extractor (text + tables + images) | Variable |

## Troubleshooting

### Garbled or Missing Text
- Use **Marker** for better text extraction
- Check if PDF is password-protected

### Images Not Extracted
- Some PDFs use different embedding methods
- Check both `images/` folder and root output folder
- Try Marker for better image detection

### Slow Processing (Marker)
- GPU significantly accelerates processing
- Models are cached after first run
- Use `--max-pages` option to limit scope

## File Structure

```
skills/pdf-to-markdown/
├── SKILL.md                    # This file
├── scripts/
│   ├── pdf_to_markdown_simple.py   # Fast method
│   ├── pdf_to_markdown_marker.py   # High quality method
│   └── pdf_extractor.py           # Multi-format extractor
├── examples/
│   └── sample_output.md         # Example conversion
└── README.md                    # Quick reference
```

## Examples

See `examples/sample_output.md` for a complete example of converted academic paper.

## Dependencies

```bash
# Core (always needed)
pip install pymupdf

# Optional - High quality conversion
pip install marker-pdf

# Optional - Table extraction
pip install tabula-py  # Requires Java
```

## Performance Notes

- **First run**: Marker downloads models (~3GB)
- **Subsequent runs**: Much faster due to caching
- **GPU recommended**: For Marker, GPU dramatically improves speed
- **Memory**: Marker requires more RAM than PyMuPDF
