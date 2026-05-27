# PDF to Markdown Converter

Fast and high-quality PDF to Markdown conversion for research documents.

## Quick Start

### Fast Method (~5 seconds)
```bash
pip install pymupdf
python scripts/pdf_to_markdown_simple.py "paper.pdf"
```

### High Quality Method (~20 minutes)
```bash
pip install marker-pdf
python scripts/pdf_to_markdown_marker.py "paper.pdf"
```

## Scripts

| Script | Method | Speed | Quality |
|--------|--------|-------|---------|
| `pdf_to_markdown_simple.py` | PyMuPDF | ~5 sec | ⭐⭐⭐ |
| `pdf_to_markdown_marker.py` | Marker AI | ~20 min | ⭐⭐⭐⭐⭐ |

## Output

```
paper.pdf
├── paper.md           # Markdown with embedded images
└── images/            # Extracted figures
    ├── page1_fig1.png
    └── page2_fig1.jpeg
```

## When to Use Each Method

| Scenario | Method |
|----------|--------|
| Simple digital PDF | PyMuPDF |
| Complex academic paper | Marker |
| Scanned PDF (OCR needed) | Marker |
| Batch processing | PyMuPDF |

## Requirements

- Python 3.10+
- PyMuPDF (for fast method)
- marker-pdf (for high quality method, ~3GB download)
