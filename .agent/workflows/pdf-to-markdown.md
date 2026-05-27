# PDF to Markdown Conversion Workflow

> **For AI Agents**: Use this workflow when extracting content from academic PDFs for research purposes.

## Quick Start

### Method 1: Fast (Recommended for Most PDFs)

For digital PDFs with selectable text, use PyMuPDF for **fast** conversion (~5 seconds):

```bash
python skills/pdf-to-markdown/scripts/pdf_to_markdown_simple.py "input.pdf"
```

**Output:**
```
input.pdf
├── input.md              # Markdown with embedded image links
└── images/               # Extracted figures
    ├── page1_fig1.png
    └── page2_fig1.jpeg
```

### Method 2: High Quality (Recommended for Complex Academic Papers)

For AI-enhanced conversion with better layout preservation, use **Marker** (~20-30 minutes first time, ~5 min subsequent):

```bash
python skills/pdf-to-markdown/scripts/pdf_to_markdown_marker.py "input.pdf"
```

**Output:**
```
input.pdf
├── input.md              # AI-enhanced Markdown with proper formatting
├── images/               # High-quality extracted figures
│   └── _page_0_Figure_1.jpeg
└── metadata.json          # Document metadata
```

## Decision Tree

```
Is the PDF digital (selectable text)?
├── YES → Is it a complex academic paper with tables/figures?
│   ├── YES → Use Method 2 (Marker) for best quality
│   └── NO → Use Method 1 (PyMuPDF) for speed
└── NO (scanned) → Use Method 2 (Marker) with OCR
```

## Installation

```bash
# Fast method - PyMuPDF only
pip install pymupdf

# High quality method - Marker (one-time model download ~3GB)
pip install marker-pdf
```

## Workflow Steps

### Step 1: Choose Method

| Factor | PyMuPDF | Marker |
|--------|---------|--------|
| Speed | ~5 sec | ~20-30 min |
| Quality | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Tables | Basic | Advanced |
| OCR | No | Yes |
| GPU | No | Recommended |

### Step 2: Run Conversion

**Fast:**
```bash
python skills/pdf-to-markdown/scripts/pdf_to_markdown_simple.py "path/to/paper.pdf"
```

**High Quality:**
```bash
python skills/pdf-to-markdown/scripts/pdf_to_markdown_marker.py "path/to/paper.pdf"
```

### Step 3: Review Output

- Check `images/` folder for extracted figures
- Review Markdown for formatting issues
- For tables, manually copy from PDF if needed

### Step 4: Post-Processing

1. Fix any garbled text (encoding issues)
2. Verify image references are correct
3. Check for missing content in multi-column layouts
4. For tables, consider using Tabula if Marker fails

## Batch Processing

Convert all PDFs in a folder:

```bash
python skills/pdf-to-markdown/scripts/pdf_to_markdown_simple.py "path/to/pdfs/"
```

## Troubleshooting

### Garbled Text
Use Marker for better text extraction from complex layouts.

### Missing Images
Some PDFs embed images differently. Check both `images/` and root folder.

### Tables Not Extracted
Marker handles tables better. If still failing, use Tabula:
```bash
# Requires Java
pip install tabula-py
```

## File Structure

```
skills/pdf-to-markdown/
├── SKILL.md                           # This skill
├── scripts/
│   ├── pdf_to_markdown_simple.py      # Fast PyMuPDF method
│   ├── pdf_to_markdown_marker.py     # High-quality Marker method
│   └── pdf_extractor.py               # Multi-format extractor
├── examples/
│   └── sample_output.md              # Example conversion result
└── README.md                          # Quick reference
```

## Notes

- **PyMuPDF** works best for clean digital PDFs
- **Marker** downloads AI models on first run (~3GB)
- For papers behind GFW, models may download slowly
- GPU significantly speeds up Marker processing
