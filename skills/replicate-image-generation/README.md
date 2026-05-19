# Replicate Image Generation Skill

Generate AI images using Replicate API. Primary: Nano Banana Pro (clean readable text). Fallback: Recraft v4.1.

## Quick Start

```env
# .env at project root
REPLICATE_API_TOKEN=r8_xxxxxxxxxxxxxxxx
```

```bash
# Single image (always dry-run first)
python skills/replicate-image-generation/scripts/generate_image.py --dry-run --prompt "..." --output-dir "./images"
python skills/replicate-image-generation/scripts/generate_image.py --prompt "..." --output-dir "./images" --filename "my-diagram.png"

# Batch (from JSON prompts file)
python skills/replicate-image-generation/scripts/batch_generate.py --prompts "prompts.json" --output-dir "./images" --dry-run
python skills/replicate-image-generation/scripts/batch_generate.py --prompts "prompts.json" --output-dir "./images"
```

## Structure

```
replicate-image-generation/
├── SKILL.md                  # Full skill documentation
├── README.md                 # This file
├── examples/
│   └── example_prompts.md    # Example prompts
└── scripts/
    ├── __init__.py
    ├── generate_image.py     # Single image
    └── batch_generate.py    # Batch (MAX 10, 10-min cap)
```

## Safety

- **MAX 10 images per batch** — hard cap enforced
- **10-minute total time cap** — enforced per batch
- **--dry-run** — preview before any API calls
- No loops, no file watchers, no unbounded calls
