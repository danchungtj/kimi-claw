# WaveSpeed Image Generation Skill

Generate AI images using WaveSpeed API SDK for educational content.

## Quick Start

### 1. Set API Key

Add to your `.env` file:
```env
WAVESPEED_API_KEY=your_api_key_here
```

### 2. Install SDK

```bash
pip install wavespeed
```

### 3. Generate an Image

```bash
python scripts/generate_image.py \
  --prompt "Educational chemistry pH scale. 16:9 landscape..." \
  --output "ph_scale.png"
```

## Directory Structure

```
wavespeed-image-generation/
├── SKILL.md                    # Complete skill documentation
├── README.md                   # This file
├── scripts/
│   ├── generate_image.py       # Reusable single image generator
│   └── generate_batch_images.py # Batch generation template
└── examples/
    └── example_prompts.md      # Library of example prompts
```

## Usage

### Command-Line (Single Image)

```bash
python scripts/generate_image.py --prompt "Your prompt" --output "filename.png"
```

### Batch Generation

1. Copy `scripts/generate_batch_images.py`
2. Modify the `images` list with your prompts
3. Run: `python generate_batch_images.py`

### In Code

```python
from wavespeed import Client

client = Client(api_key="your_key")
result = client.run(
    model="google/nano-banana-pro/text-to-image",
    input={
        "prompt": "Your detailed prompt",
        "width": 1920,
        "height": 1080,
        "num_inference_steps": 20,
        "guidance_scale": 7.5
    }
)
image_url = result['outputs'][0]
```

## Workflow Access

Use `/wavespeed` command to access the workflow guide.

## Documentation

- **Full Documentation**: `SKILL.md`
- **Example Prompts**: `examples/example_prompts.md`
- **Workflow Guide**: `../../workflows/wavespeed.md`

## Key Features

- ✅ 16:9 landscape format (1920x1080)
- ✅ Images under 500KB
- ✅ Tight cropping with minimal whitespace
- ✅ Educational diagram optimized prompts
- ✅ Command-line and batch generation support

## Model

**Model**: `google/nano-banana-pro/text-to-image`  
**Provider**: WaveSpeed API  
**SDK Version**: 1.0.8 (verified)

## Support

For issues or questions, see `SKILL.md` troubleshooting section.
