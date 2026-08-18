# PDF / Image → Markdown

Canonical pipeline for converting PDFs and images to Markdown.

## Entry Point

```bash
python scripts/pdf_to_markdown.py <input.pdf|input.png|input.jpg|folder/>
```

## Dependencies

```bash
pip install -r skills/pdf-to-markdown/requirements.txt
```

Set `SILICON_FLOW_API_KEY` in your environment or pass `--api-key`.

## Pipeline

- **Fast path:** PyMuPDF extracts clean digital pages locally.
- **Accurate path:** GLM-4.5V via Siliconflow handles complex pages, tables, scans, and figures.
- Embedded images are saved to `images/` and captioned by the VLM.
- `metadata.json` records sources, confidence, token usage, and estimated cost per page.

## Files

| File | Purpose |
|---|---|
| `scripts/pdf_to_markdown.py` | Main CLI (canonical) |
| `skills/pdf-to-markdown/SKILL.md` | Skill definition |
| `.agent/workflows/pdf-to-markdown.md` | Agent workflow |
| `skills/pdf-to-markdown/requirements.txt` | Python dependencies |

## Old Scripts

`skills/pdf-to-markdown/scripts/pdf_to_markdown_simple.py` and `pdf_to_markdown_marker.py` are kept for reference but are no longer the canonical method.
