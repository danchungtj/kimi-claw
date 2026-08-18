# PDF / Image → Markdown Conversion Skill

## Purpose

Convert PDF documents and images into clean, structured Markdown using a hybrid pipeline:

- **Fast path:** PyMuPDF extracts clean digital-text pages locally.
- **Accurate path:** GLM-4.5V via Siliconflow handles complex pages, tables, scanned documents, and images.

Extracted embedded images are saved separately and captioned by the VLM. A `metadata.json` file captures per-page sources, confidence, token usage, and cost estimates.

## When to Use

Use this skill when you need high-quality Markdown from:
- Academic papers with tables and formulas
- Scanned PDFs or screenshots
- Mixed documents with diagrams and figures
- Single images containing text

## Requirements

```bash
pip install pymupdf pillow requests
# or
pip install -r skills/pdf-to-markdown/requirements.txt
```

Environment variable:
```bash
export SILICON_FLOW_API_KEY=sk-...
```

Or pass `--api-key` directly.

## Quick Start

```bash
python scripts/pdf_to_markdown.py research/paper.pdf
python scripts/pdf_to_markdown.py scans/ --output ./out
python scripts/pdf_to_markdown.py screenshot.png
```

## CLI Reference

```
python scripts/pdf_to_markdown.py <input> [options]

Options:
  -o, --output DIR          Output directory (default: <input_stem>/)
  --dpi INT                 DPI for rendering PDF pages (default: 200)
  --model MODEL             Siliconflow model name (default: zai-org/GLM-4.5V)
  --api-base URL            Siliconflow endpoint (default: https://api.siliconflow.cn/v1)
  --api-key KEY             API key (or set SILICON_FLOW_API_KEY)
  --max-vlm-pages INT       Safety cap on VLM calls per document (default: 50)
  --all-vlm                 Send every page to VLM (slower, more accurate, more expensive)
  --no-caption              Skip VLM captioning of extracted images
  --dry-run                 Show what would be processed without calling API
```

## Output Structure

```
output/
├── <name>.md
├── metadata.json
└── images/
    ├── <name>_p1_img1.png
    └── ...
```

## How It Works

1. **Preprocessor** renders each PDF page to an image and classifies it.
2. **Router** sends clean text pages to PyMuPDF; complex/scanned/table pages to GLM-4.5V.
3. **VLM OCR** returns Markdown + detected elements + confidence.
4. **Image Extraction** saves embedded images and captions them with GLM-4.5V.
5. **Post-processor** merges pages, normalizes formatting, and inserts image references.

## Architecture Inspiration

- **olmOCR:** page-grouping, retry strategy, natural reading order prompts
- **GLM-OCR:** layout-aware element detection, table/formula emphasis, result formatting

## Notes

- This skill replaces the old Marker/PyMuPDF-only scripts. The old scripts remain in `skills/pdf-to-markdown/scripts/` for reference but the canonical entry point is now `scripts/pdf_to_markdown.py`.
- Default cost guardrail: max 50 pages per document sent to VLM. Increase with `--max-vlm-pages` if needed.
