# PDF / Image → Markdown Hybrid Pipeline — 2026-06-30

## What We Built

Replaced the old `pdf-to-markdown` skill with a more robust hybrid pipeline that converts PDFs and images into structured Markdown, extracts embedded images with VLM captions, and writes a `metadata.json` file.

## Files Created / Updated

- `scripts/pdf_to_markdown.py` — Canonical entry point. Lives in `/scripts/` per repo rule.
- `skills/pdf-to-markdown/SKILL.md` — Updated skill definition pointing to the canonical script.
- `skills/pdf-to-markdown/README.md` — Explains the new pipeline and notes old scripts kept for reference.
- `skills/pdf-to-markdown/requirements.txt` — Dependencies: `pymupdf`, `pillow`, `requests`.
- `.agent/workflows/pdf-to-markdown.md` — Updated agent workflow with CLI options and output structure.
- Old scripts kept for reference:
  - `skills/pdf-to-markdown/scripts/pdf_to_markdown_marker.py`
  - `skills/pdf-to-markdown/scripts/pdf_to_markdown_simple.py`
- `AGENTS.md` — Added canonical script/skill/workflow references and a hard rule to use `scripts/pdf_to_markdown.py`.

## Pipeline Design

1. **Preprocessor** renders PDF pages to images.
2. **Router** classifies each page:
   - Clean digital text → PyMuPDF fast extraction.
   - Tables, scans, figures, mixed layout → `zai-org/GLM-4.5V` via Siliconflow OpenAI-compatible `/chat/completions`.
3. **Image Extraction** saves embedded figures and captions them with GLM-4.5V.
4. **Post-processor** merges pages into one Markdown file and inserts image references.

## Key Implementation Details

- **Model**: `zai-org/GLM-4.5V` hosted on Siliconflow.
- **API**: OpenAI-compatible endpoint `https://api.siliconflow.cn/v1/chat/completions`.
- **API key**: Loaded from `.env` (`SILICON_FLOW_API_KEY`) or passed via `--api-key`.
- **Page classifier**: Heuristic detection of tables via multi-column lines and numeric density, plus image/scanned-page checks.
- **JSON cleanup**: Strips GLM-4.5V `<|begin_of_box|>` / `<|end_of_box|>` tokens, markdown fences, and outer quotes before parsing VLM responses.
- **Safety guardrail**: `--max-vlm-pages` defaults to 50 to cap cost.
- **Cost override**: `--all-vlm` sends every page to the VLM if accuracy is more important than cost.
- **Dry-run**: Always supports `--dry-run` to preview routing before calling the API.

## Lessons Learned

- GLM-4.5V does not always return clean JSON; robust post-processing of special tokens is essential.
- A hybrid approach is much cheaper than sending every page to a VLM while still handling complex tables and scans well.
- olmOCR and GLM-OCR GitHub repos provided useful prompt/page-grouping inspiration, but no local model is needed for this repo's low-volume usage.
- Keeping old scripts in `skills/pdf-to-markdown/scripts/` for reference is fine, but the canonical entry point must stay in `/scripts/`.

## Next Steps / Open Questions

- Test the pipeline on a wider variety of PDFs (academic papers, scanned documents, screenshots).
- Consider adding batch support or progress bars for large documents.
- Evaluate whether GLM-4.5V's Markdown output needs normalization for headings, lists, or math.
