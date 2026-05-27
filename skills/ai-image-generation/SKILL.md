---
name: AI Image Generation Workflow
description: Unified workflow for generating, compressing, and inserting images into HTML pages. Replicate primary, WaveSpeed fallback. Always compress to under 100KB.
trigger: "generate image", "infographic", "diagram", "compress image"
priority: P1
---

# AI Image Generation Workflow

> **CRITICAL**: This is a 3-step workflow. Never skip steps.

## Step 1: Generate Image

### Primary: Replicate (No GFW Issues)

```bash
python skills/replicate-image-generation/scripts/batch_generate.py \
    --prompts "path/to/prompts.json" \
    --output-dir "./research/images/project-name"
```

**Prompt JSON format:**
```json
{
  "model": "google/nano-banana-pro",
  "format": "png",
  "width": 1280,
  "height": 720,
  "prompts": [
    {
      "name": "image-name",
      "prompt": "Educational diagram showing..."
    }
  ]
}
```

### Fallback: WaveSpeed (For GFW Users)

```bash
cd skills/wavespeed-image-generation/scripts
python heartbeat_batch_generate_dns_patch.py \
    --prompts "path/to/prompts.json" \
    --output-dir "./research/images/project-name"
```

## Step 2: Compress to Under 100KB (MANDATORY)

**ALWAYS run compression after generation:**

```bash
python skills/ai-image-generation/scripts/compress.py
```

**What it does:**
- Resizes to max 640px width
- Converts PNG → JPG (quality=75)
- Ensures under 100KB for web performance

**Output:** `{filename}.jpg` in same folder

## Step 3: Insert into HTML

Add compressed JPG to page:

```html
<img src="images/project-name/image-name.jpg" alt="Description">
```

## Model Selection Guide

| Model | Provider | Best For | Text Quality |
|-------|----------|----------|--------------|
| Nano Banana Pro | Replicate | **PRIMARY**: Educational diagrams, labeled schematics | Excellent |
| Recraft v4.1 | Replicate | Fallback if text garbled | Good |
| Nano Banana Pro | WaveSpeed | Fallback if Replicate unavailable | Excellent |

## Quick Reference

```
1. Generate (Replicate) → 2. Compress (<100KB) → 3. Insert into HTML
```

## Error Handling

| Issue | Solution |
|-------|----------|
| Text garbled | Switch to Recraft v4.1, use minimal text |
| Connection timeout | Use WaveSpeed fallback |
| Image > 500KB | Run compress script |
| File not found | Check output-dir path |

## Related Skills

- `replicate-image-generation` — Detailed Replicate API usage
- `wavespeed-image-generation` — Detailed WaveSpeed API usage
