---
name: WaveSpeed Image Generation
description: Generate AI images using WaveSpeed API SDK. Use when creating educational diagrams, scientific visualizations, or any AI-generated images with specific requirements (16:9 landscape, cropped, under 1MB).
---

# WaveSpeed Image Generation Skill

> **🔴 CRITICAL**: When generating images behind the GFW (China), you MUST use the DNS-patched script to avoid connection timeouts. See [DNS Patch Solution](#dns-patch-solution-critical) below.

## When to Use This Skill

Use this skill when you need to:
- Generate AI images for educational content (chemistry diagrams, physics visualizations, mathematics graphs, etc.)
- Create scientific illustrations with specific requirements
- Generate images in 16:9 landscape format
- Ensure images are cropped tightly with minimal whitespace
- Keep image file sizes under 500KB

## DNS Patch Solution (CRITICAL)

### The Problem

When generating images behind the GFW with VPN active, the standard WaveSpeed SDK times out with:
```
ConnectTimeout: Connection to api.wavespeed.ai timed out (connect timeout=120.0)
```

**Root Cause**: DNS resolution timeout inside Python's `requests` library during HTTPS requests, even though:
- `nslookup api.wavespeed.ai` works (resolves to `49.51.190.24` - Tencent CLB in China)
- Raw TCP socket connection to `49.51.190.24:443` succeeds
- SSL handshake succeeds

### The Solution

**ALWAYS use `heartbeat_batch_generate_dns_patch.py`** instead of the standard scripts.

This DNS-patched script:
1. **Bypasses DNS resolution** by using IP `49.51.190.24` directly
2. **Adds Host header** (`Host: api.wavespeed.ai`) for proper routing
3. **Disables SSL verification** (`verify=False`) since certificate is for domain, not IP
4. **Submits in batches** (default: 3 images at a time)
5. **Polls for completion** (default: every 120 seconds)
6. **Auto-downloads** images when ready

**Usage:**
```bash
python .agent/skills/wavespeed-image-generation/scripts/heartbeat_batch_generate_dns_patch.py \
  --prompts "path/to/prompts.json" \
  --output-dir "./images" \
  --batch-size 3 \
  --poll-interval 120 \
  --max-retries 8
```

**Success Rate**: 100% (8/8 images generated successfully in production test)

### Prerequisites

1. **VPN Active**: Ensure "Let's VPN" (LetsTAP adapter) is connected
   ```powershell
   Get-NetAdapter | Where-Object {$_.Name -like "*TAP*"}
   # Status should show "Up"
   ```

2. **API Key**: Set in `.env` file at project root
   ```env
   WAVESPEED_API_KEY=your_key_here
   ```

3. **Load Environment Variables**: Before running the script
   ```powershell
   $envContent = Get-Content ".env" -Raw
   foreach ($line in $envContent -split "`n") {
       $line = $line.Trim()
       if ($line -and -not $line.StartsWith('#')) {
           $parts = $line -split '=', 2
           if ($parts.Length -eq 2) {
               [System.Environment]::SetEnvironmentVariable($parts[0].Trim(), $parts[1].Trim(), 'Process')
           }
       }
   }
   ```

## WaveSpeed API Configuration

### Environment Variables

Required in `.env` file:
```env
WAVESPEED_API_KEY=your_api_key_here
```

### SDK Installation

```bash
pip install wavespeed
```

**Version:** 1.0.8 (verified working)

## Image Generation Workflow

### Choose Your Workflow

**Which workflow should you use?**

| Workflow | Best For | Time Commitment | Human Intervention |
|----------|----------|-----------------|-------------------|
| **Autonomous** | 40+ hour operations, many pages | Walk away for days | None - fully automated |
| **Manual Dashboard** | Sitting at computer, want visual confirmation | Active monitoring | Download from dashboard |
| **Single Image** | One-off images, quick tests | 5-10 minutes | Minimal |

**Decision Guide:**
- 📦 **Many images (50+)** → Use Autonomous Pipeline
- 👀 **Want to see images as they generate** → Use Manual Dashboard
- 🎯 **Single image or small batch (1-5)** → Use Single Image script

---

### Autonomous Pipeline (RECOMMENDED for 40+ hour operations)

For fully autonomous operation with many teaching pages:

**Step 1: Add placeholders to HTML files**
```html
<!-- IMAGE_PLACEHOLDER
id: img-projectile-motion
filename: projectile-motion-diagram.png
prompt: Educational physics projectile motion diagram. 16:9 landscape.
LAYOUT:
- Parabolic trajectory
LABELS:
- "Initial velocity v₀"
- "Range R"
Clean physics diagram style.
-->
<div id="img-projectile-motion">
    <p>[Image: Generating...]</p>
</div>
```

**Step 2: Run autonomous pipeline**
```bash
python .agent/skills/wavespeed-image-generation/scripts/autonomous_image_pipeline.py \
  --html-dir ./IB-Physics \
  --batch-size 3 \
  --poll-interval 180
```

**What happens:**
1. **Extract:** Scans all HTML files for `<!-- IMAGE_PLACEHOLDER -->` comments
2. **Generate:** Submits prompts to WaveSpeed API in batches of 3
3. **Poll:** Checks every 3 minutes if images are ready
4. **Download:** Downloads images as they become available
5. **Integrate:** Automatically updates HTML files with `<img>` tags
6. **Verify:** Generates completion report

**Walk away for 40 hours, return to fully integrated pages!** ✨

---

### Manual Dashboard Workflow (for active monitoring)

For when you're sitting at your computer and want to see images as they generate:

**Step 1: Extract placeholders (optional)**
```bash
# If you have IMAGE_PLACEHOLDER comments in HTML
python extract_placeholders.py --html-dir ./IB-Physics --output prompts.json

# Or create prompts.json manually
```

**Step 2: Submit prompts in batches**
```bash
python .agent/skills/wavespeed-image-generation/scripts/manual_dashboard_workflow.py \
  --prompts prompts.json \
  --batch-size 3
```

**Step 3: Download from dashboard**
1. Go to https://wavespeed.ai/dashboard
2. Wait for images to generate (20-40 min each)
3. Download images as they appear (1.png, 2.png, 3.png, etc.)
4. Rename according to script output

**Step 4: Integrate into HTML**
```bash
# Move images to project directory
Copy-Item Downloads/*.png ./IB-Physics/images/

# Update HTML files
python integrate_images.py \
  --prompts prompts.json \
  --images-dir ./IB-Physics/images
```

**Advantages:**
- ✅ Visual confirmation of each image
- ✅ Can reject/regenerate bad images immediately
- ✅ See progress in real-time

**Best for:** 5-20 images when you're actively working

---

### Manual Workflow (for single images or small batches)

### 1. Identify Image Requirements

From HTML placeholders or user requests, extract:
- **Content description**: What should the image show?
- **Format**: Landscape (16:9, 1920x1080)
- **Style**: Educational diagram, scientific illustration, etc.
- **Labels/Text**: What text should appear in the image?

### 2. Craft Effective Prompts

**Prompt Structure:**
```
Educational [subject] diagram/illustration. 16:9 wide landscape format.

LAYOUT:
- [Describe main components and their positions]
- [Specify arrangement: left/right, top/bottom, center]

LABELS:
- "[Label 1]"
- "[Label 2]"
- [List all text that should appear]

NOTES/ARROWS:
- [Describe any arrows, connections, or annotations]

Clean [style] style with clear labels. Crop tightly to content - minimal whitespace above and below.
```

**Example Prompt (pH Scale):**
```
Educational chemistry pH scale infographic. 16:9 wide landscape format.

LAYOUT:
- Horizontal bar showing pH scale from 0 to 14
- Numbers 0-14 clearly labeled below the bar

COLOR GRADIENT:
- pH 0-3: RED (strongly acidic)
- pH 7: GREEN (neutral)
- pH 11-14: DARK BLUE (strongly basic)

LABELED SUBSTANCES:
- Battery acid at pH 1
- Water at pH 7
- Bleach at pH 13

Clean infographic style with clear labels. Crop tightly to content - minimal whitespace.
```

### 3. Generate Image Using Script

Use the reusable script in `scripts/generate_image.py`:

```bash
python .agent/skills/wavespeed-image-generation/scripts/generate_image.py \
  --prompt "Your detailed prompt here" \
  --output "output_filename.png"
```

**Or** create a custom script for batch generation (see examples in `scripts/` folder).

### 4. Verify Generated Image

After generation:
1. **Check artifacts folder**: `C:\Users\zhang\.gemini\antigravity\brain\{conversation-id}\`
2. **Verify image matches prompt**: Open and review
3. **Check file size**: Should be under 1MB
4. **Check dimensions**: Should be 1920x1080 (16:9)
5. **Check cropping**: Minimal whitespace above/below

### 5. Move to Project Images Folder

```bash
Copy-Item "C:\Users\zhang\.gemini\antigravity\brain\{conversation-id}\{filename}.png" \
  "{project-path}\images\{final-name}.png"
```

### 6. Integrate into HTML

Replace placeholder with:
```html
<div class="figure">
    <img src="images/{filename}.png" 
         alt="Descriptive alt text" 
         style="width: 100%; height: auto; border-radius: 8px; display: block;">
</div>
```

## WaveSpeed SDK Usage

### Basic Pattern

```python
from wavespeed import Client

# Initialize client
client = Client(api_key="your_api_key")

# Generate image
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

# Result structure: {'outputs': [url]}
image_url = result['outputs'][0]
```

### Response Handling

The SDK returns a dictionary with an `outputs` array containing the image URL:
```python
{
    'outputs': ['https://d1q70pf5vjeyhc.cloudfront.net/...']
}
```

Download the image from the URL and save locally.

## Common Image Types for IB Chemistry

### 1. Process Diagrams
- Buffer mechanisms
- Voltaic/Electrolytic cells
- Reaction pathways

**Prompt Tips:**
- Use "process flow diagram" style
- Include arrows showing direction
- Label each step clearly

### 2. Scientific Apparatus
- Standard Hydrogen Electrode
- Laboratory setups
- Experimental equipment

**Prompt Tips:**
- Use "laboratory apparatus diagram" style
- Label all components
- Show connections clearly

### 3. Graphs and Charts
- pH scale
- Energy profiles
- Concentration vs. time

**Prompt Tips:**
- Specify axis labels
- Include units
- Mark key points (equilibrium, maximum, etc.)

### 4. Molecular/Structural Diagrams
- Crystal lattices
- Molecular structures
- Bonding diagrams

**Prompt Tips:**
- Specify 3D or 2D representation
- Label atoms/ions
- Show bonds clearly

## Troubleshooting

### Issue: Image has too much whitespace

**Solution:** Add to prompt:
```
Crop tightly to content - minimal whitespace above and below.
```

### Issue: Image file size > 500KB

**Solution:** 
- WaveSpeed typically generates 300-500KB images
- If larger, reduce `num_inference_steps` to 15 or adjust `guidance_scale` to 7.0

### Issue: Text in image is unclear

**Solution:**
- List all text in LABELS section of prompt
- Use quotes around exact text
- Specify "clear labels" in style description

### Issue: Connection Timeouts / Slow Downloads

**Root Cause:** The timeout is **on our side** (60s in `requests.get`), not the WaveSpeed API. The API queues image generation requests and they can take 3-10 minutes to complete. Our script times out before the images are ready.

**Symptoms:**
- `ConnectTimeout` errors when trying to download images
- Script hangs for extended periods
- Downloads fail after 60 seconds

**Solution 1 - Heartbeat Polling (RECOMMENDED):**

Use the new `heartbeat_batch_generate.py` script that:
1. **Submits prompts in batches** (default: 3 at a time)
2. **Polls every N seconds** (default: 180s = 3 minutes) to check if images are ready
3. **Retries failed downloads** with exponential backoff (up to 5 attempts)
4. **Saves progress** to resume interrupted sessions

**Usage:**
```bash
# Create prompts file (JSON format)
# File: prompts.json
[
  {"filename": "diffraction-pattern.png", "prompt": "Educational physics diagram..."},
  {"filename": "interference.png", "prompt": "Wave interference visualization..."}
]

# Run heartbeat batch generator
python .agent/skills/wavespeed-image-generation/scripts/heartbeat_batch_generate.py \
  --prompts prompts.json \
  --output-dir ./IB-Physics/images \
  --batch-size 3 \
  --poll-interval 180

# Script will:
# 1. Submit 3 prompts to WaveSpeed API (returns immediately with URLs)
# 2. Wait 10 seconds
# 3. Submit next 3 prompts
# 4. Start polling every 3 minutes to check if images are ready
# 5. Download images as they become available
# 6. Save progress to wavespeed_progress.json
```

**Resume Interrupted Session:**
```bash
# If script is interrupted, resume from saved progress
python heartbeat_batch_generate.py \
  --resume wavespeed_progress.json \
  --output-dir ./IB-Physics/images
```

**Key Features:**
- **Batch Submission**: Submits 3 prompts at a time (configurable with `--batch-size`)
- **Heartbeat Polling**: Checks every 3 minutes (configurable with `--poll-interval`)
- **Retry Logic**: Retries failed downloads up to 5 times (configurable with `--max-retries`)
- **Progress Saving**: Saves progress after each batch and download
- **Resume Support**: Can resume from saved progress if interrupted

**Solution 2 - Manual Dashboard Download:**

1. **Let the script run** - Even if downloads fail, images are still being generated on WaveSpeed's servers
2. **Check WaveSpeed Dashboard** - Go to https://wavespeed.ai/dashboard
3. **Download images manually** - Find your generated images in the dashboard
4. **Place in images folder** - Move downloaded images to `{project}/images/` directory
5. **Rename appropriately** - Use descriptive names matching the prompts
6. **Integrate into HTML** - Replace placeholders with `<img>` tags

**Workflow Example:**
```bash
# 1. Run batch generation script (will likely timeout on downloads)
python generate_physics_images.py

# 2. User manually downloads from dashboard to Downloads folder
# Files will be named like: 1.png, 2.png, 3.png, etc.

# 3. Analyze downloaded images to identify which is which
view_file("Downloads/1.png")  # Check what this image shows

# 4. Rename and move to project
Copy-Item "Downloads/1.png" "IB-Physics/images/diffraction-patterns.png"

# 5. Integrate into HTML
# Replace placeholder with <img src="images/diffraction-patterns.png">
```

**Best Practice:** For batch generation, use the heartbeat polling script for automated workflow, or generate 2-3 images at a time and manually download from dashboard if you prefer visual confirmation.


### Issue: 503 Service Unavailable

**Note:** This is often a false error. Check artifacts folder for recently generated image with matching timestamp.

## Best Practices

1. **Be Specific**: Detailed prompts produce better results
2. **Use Sections**: Break prompts into LAYOUT, LABELS, NOTES sections
3. **Specify Style**: Always end with style description
4. **Verify Before Moving**: Check image quality before integrating
5. **Consistent Naming**: Use descriptive, lowercase filenames with hyphens

## Example Workflows

See `scripts/` folder for complete examples:
- `generate_single_image.py` - Generate one image
- `generate_batch_images.py` - Generate multiple images from a list
- `generate_chemistry_diagrams.py` - Chemistry-specific batch generation

## Script Reference

All scripts are located in `.agent/skills/wavespeed-image-generation/scripts/`

### Main Script: `generate_image.py`

Reusable script for generating single images with command-line arguments.

**Usage:**
```bash
python generate_image.py --prompt "Your prompt" --output "filename.png"
```

**Features:**
- Loads API key from environment
- Handles SDK response parsing
- Downloads and saves image
- Reports file size
- Error handling with detailed messages

## Post-Generation: Compress Images (REQUIRED)

**After generating images, ALWAYS compress to under 100KB:**

```bash
python skills/ai-image-generation/scripts/compress.py
```

This script:
- Resizes images to max 640px width
- Converts PNG to JPG with quality=75
- Ensures file sizes are under 100KB for web performance
