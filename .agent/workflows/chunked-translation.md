# Chunked Translation Workflow

> **For AI Agents**: Translate large Chinese documents to English with resume capability.

## Overview

Translate large documents by splitting into chunks and processing one at a time. Progress is saved after every chunk, so you can interrupt anytime and resume later.

## Quick Start

```bash
python skills/translate-chunked/translate.py --input "path/to/document.md" --output "path/to/translated.md"
```

## Workflow

### 1. Prepare Input

Put your source document in a project folder. Images should be in `images/` subfolder.

### 2. Run Translation

```bash
# Full translation
python skills/translate-chunked/translate.py \
  --input "plans/IPO-Prospectus/IPO-Prospectus.md" \
  --output "plans/IPO-Prospectus/IPO-Prospectus-English.md"
```

### 3. Interrupt & Resume

**Ctrl+C** to stop anytime. Progress is saved to `.progress.json`.

**Resume with same command** — it picks up automatically.

## API Keys

Keys loaded from `.env` in project root:
```
DEEPSEEK_API_KEY=sk-xxx  # Primary (DeepSeek Chat)
SILICON_FLOW_API_KEY=sk-xxx  # Fallback (DeepSeek-V3)
```

## How It Works

1. Splits markdown into ~1500-char chunks
2. Translates chunk by chunk with DeepSeek
3. Falls back to Silicon Flow if DeepSeek fails
4. Saves progress to `.progress.json` after each chunk
5. Resumes from last successful chunk on restart

## Progress File

`.progress.json` structure:
```json
{
  "input_path": "source.md",
  "output_path": "translated.md",
  "completed": ["translated chunk 1", "translated chunk 2", ...]
}
```

Delete `.progress.json` to start fresh.
