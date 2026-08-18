# PDF / Image → Markdown Conversion Workflow

> **For AI Agents**: Use this workflow when extracting content from PDFs or images into Markdown.

## Quick Start

```bash
python scripts/pdf_to_markdown.py "path/to/document.pdf"
python scripts/pdf_to_markdown.py "path/to/screenshot.png"
python scripts/pdf_to_markdown.py "path/to/pdfs/" --output ./markdown-out
```

**Output:**
```
document/
├── document.md          # Clean Markdown
├── metadata.json        # Per-page source, confidence, token usage, cost
└── images/              # Extracted figures with VLM captions
    ├── document_p1_img1.png
    └── ...
```

## Requirements

```bash
pip install pymupdf pillow requests
```

Set your Siliconflow API key:

```bash
export SILICON_FLOW_API_KEY=sk-...
```

Or pass `--api-key` to the script.

## How It Works

1. **Preprocessor** renders PDF pages to images.
2. **Router** decides per page:
   - Clean digital text → PyMuPDF fast extraction
   - Tables, scans, figures, low text, or mixed layout → GLM-4.5V via Siliconflow
3. **Image Extraction** saves embedded figures and captions them with GLM-4.5V.
4. **Post-processor** merges pages into one Markdown file and inserts image references.

## When to Use What

| Scenario | Command |
|---|---|
| Clean digital PDF, mostly text | Default hybrid pipeline |
| Scanned document or screenshot | Default hybrid pipeline |
| Complex tables / formulas | Default hybrid pipeline, or `--all-vlm` |
| Many pages, cost-sensitive | Lower `--max-vlm-pages` |

## Decision Tree

```
Input is PDF or image?
├── Image (png/jpg) → Send to GLM-4.5V directly
└── PDF → For each page:
    ├── Clean digital text page → PyMuPDF
    └── Scanned / table / figure / low text → GLM-4.5V
```

## Full CLI Reference

```bash
python scripts/pdf_to_markdown.py <input> [options]

Options:
  -o, --output DIR          Output directory
  --dpi INT                 DPI for PDF page rendering (default: 200)
  --model MODEL             Siliconflow model name (default: zai-org/GLM-4.5V)
  --api-base URL            Siliconflow endpoint
  --api-key KEY             API key (or use SILICON_FLOW_API_KEY env var)
  --max-vlm-pages INT       Max pages sent to VLM per document (default: 50)
  --all-vlm                 Send every page to VLM
  --no-caption              Skip image captioning
  --dry-run                 Preview files without calling API
```

## Workflow Steps

### Step 1: Choose Input

Single PDF, single image, or folder of PDFs/images.

### Step 2: Run Conversion

```bash
python scripts/pdf_to_markdown.py research/paper.pdf --output ./extracted
```

### Step 3: Review Output

- Open `<name>.md`
- Check `metadata.json` for VLM usage and confidence
- Inspect `images/` for extracted figures

### Step 4: Post-Processing

1. Fix any garbled text manually
2. Verify image references
3. Re-run with `--all-vlm` if tables are poor
4. Re-run with higher `--dpi` if scans are blurry

## Notes

- This workflow replaces the old Marker-only and PyMuPDF-only scripts.
- Old scripts remain in `skills/pdf-to-markdown/scripts/` for reference.
- The canonical entry point is `scripts/pdf_to_markdown.py`.
