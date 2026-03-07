# WaveSpeed Image Generation Scripts

This directory contains production-ready scripts for generating AI images using the WaveSpeed API behind the GFW (China).

## 🔴 CRITICAL: DNS Patch Required

**ALWAYS use `heartbeat_batch_generate_dns_patch.py`** for image generation. This is the ONLY script that works reliably behind the GFW with VPN.

## Production Scripts

### 1. `heartbeat_batch_generate_dns_patch.py` ⭐ **RECOMMENDED**

**Status**: ✅ Production-ready (100% success rate)

**Purpose**: Batch image generation with DNS patch for GFW environments

**Why it works**: Bypasses DNS timeout by using IP `49.51.190.24` directly with Host header

**Usage**:
```bash
# Load environment variables first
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

# Generate images
python .agent/skills/wavespeed-image-generation/scripts/heartbeat_batch_generate_dns_patch.py \
  --prompts "path/to/prompts.json" \
  --output-dir "./images" \
  --batch-size 3 \
  --poll-interval 120 \
  --max-retries 8
```

**Features**:
- DNS patch (uses IP instead of hostname)
- Batch submission (3 images at a time)
- Heartbeat polling (checks every 2 minutes)
- Auto-download when ready
- Progress saving (resume if interrupted)
- 100% success rate in production

**Prompts JSON Format**:
```json
[
  {
    "filename": "image-name.png",
    "prompt": "Educational diagram. 16:9 landscape. [Detailed description]. Crop tightly."
  }
]
```

---

### 2. `autonomous_image_pipeline.py`

**Status**: ⚠️ Needs DNS patch update

**Purpose**: Fully autonomous pipeline - extract placeholders from HTML, generate images, integrate back

**Current Issue**: Uses standard SDK without DNS patch (will timeout)

**TODO**: Update to use DNS-patched client

---

### 3. `extract_placeholders.py`

**Status**: ✅ Working (utility script)

**Purpose**: Extract image placeholders from HTML files and create prompts.json

**Usage**:
```bash
python .agent/skills/wavespeed-image-generation/scripts/extract_placeholders.py \
  --html-dir ./IB-Mathematics-AA \
  --output prompts.json
```

**Looks for**:
```html
<div class="image-placeholder">
    <p>Description</p>
    <span class="prompt">Detailed prompt here...</span>
    <span class="size-tag">16:9</span>
</div>
```

---

### 4. `integrate_images.py`

**Status**: ✅ Working (utility script)

**Purpose**: Replace image placeholders in HTML with actual `<img>` tags

**Usage**:
```bash
python .agent/skills/wavespeed-image-generation/scripts/integrate_images.py \
  --prompts prompts.json \
  --images-dir ./IB-Mathematics-AA/images \
  --html-dir ./IB-Mathematics-AA
```

**Replaces placeholders with**:
```html
<div class="figure">
    <img src="images/filename.png" 
         alt="Description" 
         style="width: 100%; height: auto; border-radius: 8px; display: block;">
    <p class="caption">Caption | 中文标题</p>
</div>
```

---

### 5. `add_bilingual_glossary.py`

**Status**: ✅ Working (utility script)

**Purpose**: Add bilingual glossaries to teaching pages

**Usage**:
```bash
python .agent/skills/wavespeed-image-generation/scripts/add_bilingual_glossary.py \
  --html-dir ./IB-Mathematics-AA
```

---

## Recommended Workflow

### For Batch Image Generation (5+ images)

1. **Create prompts.json** (manually or use `extract_placeholders.py`)
2. **Generate images** using `heartbeat_batch_generate_dns_patch.py`
3. **Integrate into HTML** using `integrate_images.py` or manually

### For Single Images

Use `heartbeat_batch_generate_dns_patch.py` with a single-item prompts.json file.

---

## Technical Details

### Why DNS Patch is Required

**Problem**: Behind GFW with VPN, Python's `requests` library times out when resolving `api.wavespeed.ai`

**Root Cause**: DNS resolution timeout during HTTPS request (even though `nslookup` works)

**Solution**: 
- Use IP `49.51.190.24` (Tencent CLB in China) directly
- Add `Host: api.wavespeed.ai` header
- Disable SSL verification (`verify=False`)

### WaveSpeed API Details

- **Endpoint**: `https://api.wavespeed.ai/api/v3/google/nano-banana-pro/text-to-image`
- **Actual Server**: `49.51.190.24` (Tencent CLB, China-based)
- **Model**: `google/nano-banana-pro/text-to-image`
- **Generation Time**: 3-10 minutes per image
- **Output**: CloudFront CDN URL

### Default Settings

- **Dimensions**: 1920x1080 (16:9)
- **Inference Steps**: 20
- **Guidance Scale**: 7.5
- **Batch Size**: 3 images
- **Poll Interval**: 120 seconds
- **Max Retries**: 8

---

## Troubleshooting

### Connection Timeouts

**Error**: `ConnectTimeout: Connection to api.wavespeed.ai timed out`

**Solution**: Use `heartbeat_batch_generate_dns_patch.py` instead of other scripts

### VPN Not Active

**Check**:
```powershell
Get-NetAdapter | Where-Object {$_.Name -like "*TAP*"}
```

**Status should show**: "Up"

### Images Not Downloading

**Check**: `wavespeed_progress.json` for task status

**Resume**:
```bash
python heartbeat_batch_generate_dns_patch.py \
  --resume wavespeed_progress.json \
  --output-dir "./images"
```

---

## Example Files

- `example_prompts.json` - Sample prompts for reference

---

## Full Documentation

See: `../.agent/skills/wavespeed-image-generation/SKILL.md`
