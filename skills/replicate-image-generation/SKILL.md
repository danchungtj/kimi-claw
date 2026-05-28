---
name: AI Image Generation
description: Generate educational images using Replicate (primary) or WaveSpeed (fallback). Compresses to under 100KB before insertion. Use for diagrams, infographics, flowcharts, visualizations.
trigger: "generate image", "generate infographic", "diagram", "flowchart", "infographic"
priority: P1
---

# AI Image Generation Workflow

> **CRITICAL**: This skill generates images, compresses them, and inserts them into HTML pages.
> **All scripts are in `/scripts/` folder — the canonical location.**

## Step 1: Generate Images

**Primary (Replicate - no GFW issues):**
```bash
python scripts/replicate_batch.py --prompts "prompts.json" --output-dir "./research/images/project"
```

**Single image:**
```bash
python scripts/replicate_generate.py --prompt "Educational diagram showing..." --output-dir "./research/images/project"
```

**Fallback (WaveSpeed - for China/GFW users):**
```bash
python scripts/wavespeed_batch_generate.py --prompts "prompts.json" --output-dir "./research/images/project"
```

**Prompt format:**
```json
{
  "model": "google/nano-banana-pro",
  "format": "png",
  "width": 1280,
  "height": 960,
  "prompts": [
    { "name": "diagram-1", "prompt": "Educational flowchart showing..." }
  ]
}
```

## Step 2: Compress Images (MANDATORY)

**After generation, ALWAYS compress to under 100KB:**

```bash
python scripts/compress.py --dir "./research/images/project"
```

**Options:**
- `--max-size 100` — Target max file size in KB (default: 100)
- `--max-width 800` — Max image width in pixels (default: 800)
- `--delete-originals` — Remove original PNG files after compression

**Example:**
```bash
python scripts/compress.py --dir "./research/images/project" --max-size 100 --delete-originals
```

## Step 3: Insert into HTML

**Update HTML to reference compressed JPG:**

```html
<img src="images/project/diagram.jpg" alt="Description">
```

---

# Replicate Image Generation

> **Hard rules:**
> - All scripts are in `/scripts/` folder — canonical location
> - **MAX 10 images per batch** — hard cap enforced by `replicate_batch.py`
> - **10-minute total time cap** per batch — enforced by `replicate_batch.py`
> - Always use `--dry-run` first to preview before generating
> - Nano Banana Pro first, Recraft v4.1 as fallback for garbled text
> - **ALWAYS compress images after generation** — use `scripts/compress.py`

## Model Strategy

| Model | Role | Best For | Text Quality |
|-------|------|----------|--------------|
| **Nano Banana Pro** (`google/nano-banana-pro`) | **Primary** | Educational diagrams, labeled schematics, textbook illustrations | Excellent |
| **Recraft v4.1** (`recraft-ai/recraft-v4.1`) | **Fallback** | Flowcharts, infographics, vector-style diagrams | Good — use minimal text in prompts |

Always attempt Nano Banana Pro first. If text is garbled, switch to Recraft v4.1 and rewrite the prompt with minimal text (icons, numbers, arrows, visual symbols instead of words).

## Scripts Location

**Canonical location:** `/scripts/`

| Script | Purpose | When to Use |
|--------|---------|-------------|
| `replicate_generate.py` | Single image | One-off image, quick test |
| `replicate_batch.py` | Batch images | Multiple images from JSON prompts file |
| `compress.py` | Compress images | **ALWAYS after generation** |
| `translate.py` | Chunked translation | Chinese to English with resume |

## Setup

API token from `.env` at project root:
```env
REPLICATE_API_TOKEN=r8_xxxxxxxxxxxxxxxx
```

No additional installation needed — uses `requests` library (built into Python).

## Single Image

```bash
# Preview first (dry run)
python scripts/replicate_generate.py --dry-run --prompt "Educational flowchart showing..." --output-dir "./research/images/my-project"

# Generate for real
python scripts/replicate_generate.py --prompt "Educational flowchart showing..." --output-dir "./research/images/my-project" --filename "my-diagram.png"

# Compress after generation
python scripts/compress.py --dir "./research/images/my-project"
```

## Batch Images

**1. Create prompts JSON file:**

```json
{
  "model": "google/nano-banana-pro",
  "format": "png",
  "width": 1280,
  "height": 960,
  "prompts": [
    { "name": "decision-tree",   "prompt": "Dark background. Decision tree. Start: WHAT DO YOU HAVE? Three branches..." },
    { "name": "escalation-ladder", "prompt": "Vertical stepped ladder infographic. Seven steps..." }
  ]
}
```

**2. Preview first:**

```bash
python scripts/replicate_batch.py --prompts "prompts.json" --output-dir "./research/images/my-project" --dry-run
```

**3. Generate for real:**

```bash
python scripts/replicate_batch.py --prompts "prompts.json" --output-dir "./research/images/my-project"
```

**4. Compress after generation (MANDATORY):**

```bash
python scripts/compress.py --dir "./research/images/my-project"
```

## Safety Guards

Both scripts enforce these limits — no matter what the prompts file says:

| Guard | Limit | Behavior |
|-------|-------|----------|
| **MAX_IMAGES** | 10 per batch | Silently truncates prompts beyond 10 |
| **MAX_TOTAL_SECONDS** | 600s (10 min) per batch | Stops after time cap |
| **Per-image budget** | `MAX_TOTAL_SECONDS / N` | Each image gets equal time share |
| **Dry run** | 0 API calls | Preview exactly what will happen |

**What does NOT happen:**
- No infinite loops
- No unbounded API calls
- No file watchers that re-trigger runs
- No auto-generated predictions without prompts file

## Prompt Writing for Educational Content

### Nano Banana Pro (best for labeled diagrams)
Include explicit text labels — it renders them cleanly:
```
Clean educational flowchart. Dark background.
START: WHAT DO YOU HAVE?
BRANCH 1 (green): TOMBSTONE/Old Letters -> Extract village name -> VillageDB -> Visit.
BRANCH 2 (yellow): Surname + Location -> WeChat Clan Group -> Call Qiaolian.
BRANCH 3 (blue): Nothing Known -> CAR Facebook Group -> Xiaohongshu -> DNA.
BOTTOM: GOAL: FIND LIVING RELATIVES.
White text on dark background. Professional textbook quality.
```

### Recraft v4.1 (for vector-style infographics)
Use minimal text — prefer visual descriptions:
```
Dark background (#0d1117). Decision tree with three color-coded branches.
Labels as numbers/icons, not words where possible.
Clean vector arrows between nodes.
Professional infographic style.
```

## Common Errors

| Error | Cause | Fix |
|-------|-------|-----|
| `429 Too Many Requests` | Rate limited | Wait 60s, retry |
| `Failed to create prediction` | Invalid model ID | Check model name exactly |
| No output URL | Prediction still processing | Poll again |
| Text garbled | Nano Banana Pro rendering issue | Switch to Recraft v4.1 |
| Image too large | Not compressed | Run `scripts/compress.py` |

## When NOT to Use This Skill

- **Textured backgrounds / sprites** → use `ai-image-generator` (Silicon Flow)
- **Stock photo downloads** → use `image-asset-downloader`
- **GFW-compatible educational images** → use `wavespeed-image-generation`
