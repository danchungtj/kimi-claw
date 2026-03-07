---
description: Generate AI images using WaveSpeed API for educational content
---

# /wavespeed - WaveSpeed Image Generation Workflow

Use this workflow when you need to generate AI images for educational content, scientific diagrams, or visualizations.

## When to Use

- Creating mathematics diagrams (graphs, geometric figures, function transformations)
- Chemistry diagrams (pH scales, cell diagrams, molecular structures)
- Physics visualizations (energy profiles, graphs)
- Biology illustrations (cell structures, processes)
- Any educational image requiring 16:9 landscape format, under 500KB

## Prerequisites

1. **API Key**: Set in `.env` file at project root
```env
WAVESPEED_API_KEY=your_key_here
```

2. **VPN Active**: Ensure "Let's VPN" (LetsTAP adapter) is connected
   - Check: `Get-NetAdapter | Where-Object {$_.Name -like "*TAP*"}`
   - Status should show "Up"

## Workflow Steps

### 1. Create Prompts JSON File

Create a JSON file with all your image prompts:

```json
[
  {
    "filename": "image-name.png",
    "prompt": "Educational mathematics diagram. 16:9 wide landscape format. [Detailed description]. Crop tightly to content - minimal whitespace."
  },
  {
    "filename": "another-image.png",
    "prompt": "Educational chemistry diagram. 16:9 wide landscape format. [Detailed description]. Crop tightly to content - minimal whitespace."
  }
]
```

**Prompt Structure:**
```
Educational [subject] [type]. 16:9 wide landscape format.

LAYOUT:
- [Main components and positions]

LABELS:
- "[Exact text 1]"
- "[Exact text 2]"

NOTES/ARROWS:
- [Connections, annotations]

Clean [style] style. Crop tightly to content - minimal whitespace.
```

### 2. Run Heartbeat Batch Generator (DNS-Patched)

**CRITICAL**: Use the DNS-patched version to avoid timeout issues behind the GFW.

```bash
# Load .env and run DNS-patched script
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

python .agent/skills/wavespeed-image-generation/scripts/heartbeat_batch_generate_dns_patch.py \
  --prompts "path/to/prompts.json" \
  --output-dir "./images" \
  --batch-size 3 \
  --poll-interval 120 \
  --max-retries 8
```

**What the DNS-patched script does:**
- Bypasses DNS resolution timeout by using IP `49.51.190.24` (Tencent CLB in China) directly
- Adds `Host: api.wavespeed.ai` header for proper routing
- Disables SSL verification (certificate is for domain, not IP)
- Submits prompts in batches of 3
- Polls every 120 seconds (2 minutes) for completion
- Retries failed downloads up to 8 times

### 3. Monitor Progress

The script will:
1. **Submit batches** - 3 images at a time with 10s delay between batches
2. **Poll for completion** - Check every 2 minutes if images are ready
3. **Download images** - Automatically download to `--output-dir` when ready
4. **Save progress** - Creates `wavespeed_progress.json` to resume if interrupted

**Expected output:**
```
[INFO] DNS patch applied - using IP 49.51.190.24 with Host header
[LOADED] 8 prompts from prompts.json
============================================================
BATCH 1/3 - Submitting 3 prompts
============================================================
[SUBMITTING] image-1.png
[QUEUED] URL: https://d2p7pge43lyniu.cloudfront.net/output/...
[SAVED] Progress saved to wavespeed_progress.json
...
[HEARTBEAT] 09:05:00 - Checking 8 pending images...
[DOWNLOADED] image-1.png (450.2 KB)
[PROGRESS] 1/8 completed, 7 pending
...
[COMPLETE] All images processed: 8/8 successful
```

### 4. Verify Generated Images

Check output directory for all images:
```bash
Get-ChildItem "./images/*.png" | Select-Object Name, Length
```

Verify each image:
- ✅ Matches prompt description
- ✅ File size < 500KB (typically 300-450KB)
- ✅ Dimensions: 1920x1080 (16:9)
- ✅ Minimal whitespace (cropped tightly)

### 5. Integrate into HTML

Replace placeholders with actual images:

```html
<!-- Before -->
<div class="image-placeholder">
    <p>Description</p>
    <span class="prompt">Detailed prompt...</span>
    <span class="size-tag">16:9</span>
</div>

<!-- After -->
<div class="figure">
    <img src="images/image-name.png" 
         alt="Descriptive alt text" 
         style="width: 100%; height: auto; border-radius: 8px; display: block;">
    <p class="caption">English Caption | 中文标题</p>
</div>
```

## Technical Details

### Why DNS Patch is Required

**Problem**: Behind the GFW with VPN, the Python `requests` library times out when resolving `api.wavespeed.ai`, even though:
- `nslookup api.wavespeed.ai` works fine (resolves to `49.51.190.24`)
- Raw TCP socket connection to `49.51.190.24:443` succeeds
- SSL handshake succeeds

**Root Cause**: DNS resolution timeout inside `requests` library during HTTPS request

**Solution**: The DNS-patched script monkey-patches `requests.post()` and `requests.get()` to:
1. Replace `https://api.wavespeed.ai` with `https://49.51.190.24`
2. Add `Host: api.wavespeed.ai` header
3. Set `verify=False` (certificate is for domain, not IP)

### WaveSpeed API Details

- **Endpoint**: `https://api.wavespeed.ai/api/v3/google/nano-banana-pro/text-to-image`
- **Actual Server**: Tencent CLB at `49.51.190.24` (China-based)
- **Model**: `google/nano-banana-pro/text-to-image`
- **Generation Time**: 3-10 minutes per image
- **Output**: CloudFront CDN URL (e.g., `https://d2p7pge43lyniu.cloudfront.net/output/...`)

### Default Settings

- **Width**: 1920px
- **Height**: 1080px (16:9 aspect ratio)
- **Inference Steps**: 20
- **Guidance Scale**: 7.5
- **Batch Size**: 3 images at a time
- **Poll Interval**: 120 seconds (2 minutes)
- **Max Retries**: 8 download attempts per image

## Troubleshooting

### Connection Timeouts

**Symptom**: `ConnectTimeout: Connection to api.wavespeed.ai timed out`

**Solution**: You're using the wrong script. Use `heartbeat_batch_generate_dns_patch.py` instead.

### Images Not Appearing on Dashboard

**Symptom**: Script times out, but no requests show on WaveSpeed dashboard

**Diagnosis**: Connection never reaches the API server (DNS or TCP issue)

**Solution**: 
1. Verify VPN is active: `Get-NetAdapter | Where-Object {$_.Name -like "*TAP*"}`
2. Test TCP connection: `python -c "import socket; s = socket.socket(); s.settimeout(30); print('TCP 443:', 'SUCCESS' if s.connect_ex(('49.51.190.24', 443)) == 0 else 'FAILED'); s.close()"`
3. Use DNS-patched script

### SSL Certificate Errors

**Symptom**: `SSLError: certificate is not valid for '49.51.190.24'`

**Solution**: The DNS-patched script already sets `verify=False`. If you see this error, you're using the wrong script.

### Too Much Whitespace in Images

**Fix**: Add to prompt: "Crop tightly to content - minimal whitespace above and below"

### Unclear Text in Images

**Fix**: List all text in LABELS section with exact quotes:
```
LABELS:
- "Exact text here"
- "Another label"
```

## Quick Reference

```bash
# Check VPN status
Get-NetAdapter | Where-Object {$_.Name -like "*TAP*"}

# Test WaveSpeed connectivity
python -c "import socket; s = socket.socket(); s.settimeout(30); print('TCP 443:', 'SUCCESS' if s.connect_ex(('49.51.190.24', 443)) == 0 else 'FAILED'); s.close()"

# Generate images (DNS-patched)
python .agent/skills/wavespeed-image-generation/scripts/heartbeat_batch_generate_dns_patch.py \
  --prompts "prompts.json" \
  --output-dir "./images" \
  --batch-size 3 \
  --poll-interval 120

# Resume interrupted session
python .agent/skills/wavespeed-image-generation/scripts/heartbeat_batch_generate_dns_patch.py \
  --resume wavespeed_progress.json \
  --output-dir "./images"
```

## Full Documentation

See: `.agent/skills/wavespeed-image-generation/SKILL.md`
