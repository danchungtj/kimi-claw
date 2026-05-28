---
name: Chunked Translation
description: Translate large Chinese documents to English. Progress saved after each chunk, can resume anytime. Loads API keys from .env.
trigger: "translate document", "chunked translation", "resume translation"
priority: P2
---

# Chunked Translation Skill

Translate large documents by splitting into manageable chunks with automatic progress saving and resume capability.

## Usage

```bash
python skills/translate-chunked/translate.py \
  --input "path/to/source.md" \
  --output "path/to/translated.md"
```

## Key Features

- **Resume capability** — Stop anytime (Ctrl+C), resume with same command
- **Progress saved** — `.progress.json` tracks completed chunks
- **API fallback** — Tries DeepSeek first, Silicon Flow as backup
- **Chunked processing** — ~1500 chars per chunk for quality translation

## API Keys

Place in `.env` at project root:
```
DEEPSEEK_API_KEY=your_key
SILICON_FLOW_API_KEY=your_key
```

## How to Resume

1. Stop with Ctrl+C anytime
2. Run same command again
3. Translation resumes from last chunk

## Clear Progress

Delete `.progress.json` to start fresh translation.
