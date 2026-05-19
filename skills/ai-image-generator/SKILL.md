---
name: AI Image Generator
description: Generate custom images, textures, and backgrounds using Silicon Flow's FLUX.1 and Stable Diffusion models. Optimized for Three.js textures, game sprites, and project backgrounds. NOT for educational infographics — use replicate-image-generation for those.
trigger: "generate texture", "make background", "generate sprite", "generate wood texture", "generate sky texture"
priority: P1
---

> **Note:** Do NOT use Silicon Flow for educational infographics or labeled diagrams. FLUX produces garbled text. Use `replicate-image-generation` (Nano Banana Pro) for educational content with readable labels.

# AI Image Generator

> **Purpose:** Generate custom images, textures, and backgrounds on-demand using AI (Silicon Flow FLUX.1, Stable Diffusion). Eliminates the need to search for stock photos when you need something specific. Works 100% in China without VPN.

---

## 🎯 Use Cases

### When to Use This Skill

**Trigger Phrases:**
- "Generate a Mars surface texture"
- "Create a wood grain texture"
- "Make a space nebula background"
- "Generate a cartoon dog sprite"
- "Create a brick wall texture for Three.js"

**Primary Use:**
- Teacher (Dan) rapidly creating project assets
- Generating textures that don't exist in stock libraries
- Creating consistent art style across projects
- Prototyping visual concepts quickly

---

## 🔑 API Configuration

### Silicon Flow Image Generation

**Environment Variable:** `SILICON_FLOW_API_KEY`

**IMPORTANT:** API keys are stored in `.env` at the project root. Always load environment variables from `.env` before running any generation commands:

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
# Now use $env:SILICON_FLOW_API_KEY
```

**Available Models:**

| Model | Speed | Quality | Best For | Cost |
|-------|-------|---------|----------|------|
| **FLUX.1-schnell** | ⚡ Fast (2-4s) | ⭐⭐⭐⭐ | Textures, backgrounds, general images | Free tier |
| **FLUX.1-dev** | 🐢 Slow (10-15s) | ⭐⭐⭐⭐⭐ | High-quality art, detailed scenes | Free tier |
| **SD 3.5 Large** | ⚡ Fast (3-5s) | ⭐⭐⭐⭐ | Realistic photos, product shots | Free tier |
| **SD 3.5 Medium** | ⚡⚡ Very Fast (2-3s) | ⭐⭐⭐ | Quick iterations, sketches | Free tier |

**Free Tier:** 500 images/month

---

## 💻 Implementation Patterns

### PowerShell Commands (Windows)

#### 1. Generate Single Image (FLUX.1-schnell - Recommended)

```powershell
# Set API key
$apiKey = $env:SILICON_FLOW_API_KEY

# Generate image
$body = @{
    model = "black-forest-labs/FLUX.1-schnell"
    prompt = "seamless wood grain texture, 4K, high detail, natural brown tones"
    image_size = "1024x1024"
    num_inference_steps = 4
    seed = -1
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "https://api.siliconflow.cn/v1/images/generations" `
    -Method POST `
    -Headers @{
        "Authorization" = "Bearer $apiKey"
        "Content-Type" = "application/json"
    } `
    -Body $body

# Download generated image
$imageUrl = $response.images[0].url
$filename = "textures/wood-grain-ai.jpg"
Invoke-WebRequest -Uri $imageUrl -OutFile $filename

Write-Host "✅ Generated: $filename"
Write-Host "🎨 Prompt: $($body.prompt)"
Write-Host "⚡ Model: FLUX.1-schnell"
```

---

#### 2. Generate with Custom Parameters

```powershell
function Generate-AIImage {
    param(
        [string]$Prompt,
        [string]$OutputFile = "images/generated.jpg",
        [string]$Size = "1024x1024",
        [string]$Model = "black-forest-labs/FLUX.1-schnell",
        [int]$Steps = 4,
        [int]$Seed = -1
    )
    
    # Create output directory if needed
    $dir = Split-Path $OutputFile -Parent
    if (!(Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
    }
    
    $apiKey = $env:SILICON_FLOW_API_KEY
    
    $body = @{
        model = $Model
        prompt = $Prompt
        image_size = $Size
        num_inference_steps = $Steps
        seed = $Seed
    } | ConvertTo-Json
    
    Write-Host "🎨 Generating image..."
    Write-Host "📝 Prompt: $Prompt"
    
    $response = Invoke-RestMethod -Uri "https://api.siliconflow.cn/v1/images/generations" `
        -Method POST `
        -Headers @{
            "Authorization" = "Bearer $apiKey"
            "Content-Type" = "application/json"
        } `
        -Body $body
    
    # Download image
    $imageUrl = $response.images[0].url
    Invoke-WebRequest -Uri $imageUrl -OutFile $OutputFile
    
    $fileSize = (Get-Item $OutputFile).Length / 1KB
    Write-Host "✅ Generated: $OutputFile ($([math]::Round($fileSize, 2)) KB)"
    Write-Host "⚡ Model: $Model"
    Write-Host "🔗 Seed: $($response.images[0].seed) (use this to regenerate exact image)"
}

# Usage examples:
# Generate-AIImage -Prompt "Mars surface texture, red rocks, realistic" -OutputFile "textures/mars-surface.jpg"
# Generate-AIImage -Prompt "wood grain, oak, seamless" -OutputFile "textures/wood-oak.jpg" -Size "512x512"
```

---

#### 3. Batch Generate Multiple Variations

```powershell
function Generate-ImageVariations {
    param(
        [string]$BasePrompt,
        [int]$Count = 3,
        [string]$OutputDir = "images",
        [string]$Prefix = "variation"
    )
    
    if (!(Test-Path $OutputDir)) {
        New-Item -ItemType Directory -Path $OutputDir -Force | Out-Null
    }
    
    for ($i = 1; $i -le $Count; $i++) {
        $filename = "$OutputDir/$Prefix-$i.jpg"
        Generate-AIImage -Prompt $BasePrompt -OutputFile $filename
        Write-Host ""
    }
    
    Write-Host "✅ Generated $Count variations in $OutputDir/"
}

# Usage:
# Generate-ImageVariations -BasePrompt "brick wall texture, red bricks" -Count 3 -OutputDir "textures" -Prefix "brick"
```

---

## 🎨 Prompt Engineering Guide

### Texture Generation

**Good Prompts:**
```
✅ "seamless wood grain texture, oak, natural brown, 4K, tileable"
✅ "brick wall texture, red bricks, weathered, high detail, seamless"
✅ "metal texture, brushed steel, realistic, industrial"
✅ "concrete texture, rough surface, gray, high resolution"
✅ "marble texture, white with gray veins, polished, seamless"
```

**Keywords to Include:**
- `seamless` or `tileable` (for repeating textures)
- `4K` or `high detail` or `high resolution`
- Material type (oak, steel, concrete, etc.)
- Color description (natural brown, dark gray, etc.)
- Surface quality (polished, rough, weathered, etc.)

---

### Background Generation

**Good Prompts:**
```
✅ "space nebula, purple and blue, stars, cosmic, 4K wallpaper"
✅ "mountain landscape, sunset, orange sky, dramatic clouds"
✅ "underwater scene, coral reef, tropical fish, clear water"
✅ "forest background, pine trees, misty morning, atmospheric"
✅ "city skyline at night, neon lights, cyberpunk style"
```

**Keywords to Include:**
- Scene description (space, mountain, underwater, etc.)
- Lighting (sunset, night, morning, etc.)
- Mood (dramatic, peaceful, mysterious, etc.)
- Style (realistic, cartoon, cyberpunk, etc.)

---

### Sprite/Character Generation

**Good Prompts:**
```
✅ "cartoon dog character, friendly, simple design, white background, game sprite"
✅ "pixel art spaceship, top-down view, blue and silver, game asset"
✅ "simple tree icon, flat design, green, transparent background"
✅ "coin sprite, gold, shiny, game collectible, isometric view"
```

**Keywords to Include:**
- Art style (cartoon, pixel art, flat design, etc.)
- View angle (top-down, side view, isometric, etc.)
- `white background` or `transparent background`
- `game sprite` or `game asset`

---

### Planet/Space Textures

**Good Prompts:**
```
✅ "Mars surface texture, red rocky terrain, craters, realistic, 4K"
✅ "Jupiter atmosphere texture, swirling clouds, great red spot, colorful"
✅ "Moon surface texture, gray craters, realistic, high detail"
✅ "Earth clouds texture, white fluffy clouds, blue sky, seamless"
```

---

## 📁 Recommended Folder Structure

```
project/
├── textures/          ← Material textures (wood, brick, metal, planet surfaces)
│   ├── wood-oak-ai.jpg
│   ├── brick-wall-ai.jpg
│   └── mars-surface-ai.jpg
├── backgrounds/       ← Scene backgrounds (space, landscapes, etc.)
│   ├── nebula-purple-ai.jpg
│   └── mountain-sunset-ai.jpg
├── sprites/           ← Game sprites, characters, icons
│   ├── dog-character-ai.png
│   └── coin-sprite-ai.png
└── generated/         ← Temporary/experimental generations
```

---

## 🚀 Common Use Cases

### Three.js Material Textures

```powershell
# Generate wood texture for Three.js material
Generate-AIImage `
    -Prompt "seamless oak wood grain texture, natural brown, 4K, tileable" `
    -OutputFile "textures/wood-oak.jpg" `
    -Size "1024x1024"

# In Three.js code:
# const texture = new THREE.TextureLoader().load('textures/wood-oak.jpg');
# texture.wrapS = THREE.RepeatWrapping;
# texture.wrapT = THREE.RepeatWrapping;
# const material = new THREE.MeshStandardMaterial({ map: texture });
```

---

### Game Backgrounds

```powershell
# Generate space background for game
Generate-AIImage `
    -Prompt "space background, stars, nebula, purple and blue, cosmic, 4K" `
    -OutputFile "backgrounds/space-bg.jpg" `
    -Size "1920x1080"
```

---

### Planet Textures for Solar System

```powershell
# Generate all planet textures
$planets = @(
    @{name="mars"; prompt="Mars surface texture, red rocky terrain, craters, realistic, 4K"},
    @{name="jupiter"; prompt="Jupiter atmosphere texture, swirling clouds, great red spot, orange and brown"},
    @{name="saturn"; prompt="Saturn atmosphere texture, pale yellow, subtle bands, realistic"},
    @{name="venus"; prompt="Venus atmosphere texture, thick yellow clouds, sulfuric acid, realistic"}
)

foreach ($planet in $planets) {
    Generate-AIImage `
        -Prompt $planet.prompt `
        -OutputFile "textures/$($planet.name)-ai.jpg" `
        -Size "2048x2048"
}
```

---

### Sprite Variations

```powershell
# Generate 3 variations of a character sprite
Generate-ImageVariations `
    -BasePrompt "cartoon dog character, friendly, simple design, white background, game sprite" `
    -Count 3 `
    -OutputDir "sprites" `
    -Prefix "dog-character"
```

---

## 🎯 AI Assistant Workflow

### When User Says: "Generate a wood texture"

**Step 1: Identify Requirements**
- Type: Texture
- Material: Wood
- Output: `textures/` folder
- Model: FLUX.1-schnell (fast, good quality)

**Step 2: Craft Prompt**
```
"seamless wood grain texture, oak, natural brown tones, 4K, high detail, tileable"
```

**Step 3: Execute Generation**
```powershell
Generate-AIImage `
    -Prompt "seamless wood grain texture, oak, natural brown tones, 4K, high detail, tileable" `
    -OutputFile "textures/wood-grain-ai.jpg" `
    -Size "1024x1024"
```

**Step 4: Report**
```
✅ Generated: textures/wood-grain-ai.jpg
🎨 Prompt: seamless wood grain texture, oak, natural brown tones, 4K, high detail, tileable
⚡ Model: FLUX.1-schnell
🔗 Seed: 1234567 (use this to regenerate exact image)
```

---

### When User Says: "Create 3 space backgrounds"

**Step 1: Identify Requirements**
- Type: Background
- Theme: Space
- Count: 3
- Output: `backgrounds/` folder

**Step 2: Execute**
```powershell
Generate-ImageVariations `
    -BasePrompt "space background, stars, nebula, cosmic, 4K wallpaper" `
    -Count 3 `
    -OutputDir "backgrounds" `
    -Prefix "space"
```

**Step 3: Report**
```
✅ Generated 3 variations in backgrounds/
📁 Files: space-1.jpg, space-2.jpg, space-3.jpg
🎨 Each image is unique (different seed)
```

---

## 📊 Model Selection Guide

| Need | Best Model | Why |
|------|-----------|-----|
| **Textures** (wood, brick, metal) | FLUX.1-schnell | Fast, seamless, realistic |
| **Backgrounds** (space, landscapes) | FLUX.1-schnell | Good quality, fast |
| **High-quality art** | FLUX.1-dev | Best quality (slower) |
| **Realistic photos** | SD 3.5 Large | Photorealistic |
| **Quick iterations** | SD 3.5 Medium | Fastest |

---

## ⚙️ Advanced Parameters

### Image Sizes

```powershell
# Common sizes
"512x512"    # Small, fast generation
"1024x1024"  # Standard (recommended)
"2048x2048"  # High resolution (slower)
"1920x1080"  # Widescreen background
"1080x1920"  # Portrait/mobile
```

### Inference Steps

```powershell
# FLUX.1-schnell
num_inference_steps = 4   # Recommended (fast, good quality)

# FLUX.1-dev
num_inference_steps = 20  # Recommended (slower, best quality)

# SD 3.5
num_inference_steps = 28  # Recommended
```

### Seed Control

```powershell
seed = -1        # Random (different image each time)
seed = 1234567   # Fixed (same image every time - useful for iterations)
```

---

## 🔐 Security & Best Practices

### API Key Storage
- ✅ Store in `.env` file (gitignored)
- ✅ Use `$env:SILICON_FLOW_API_KEY`
- ❌ Never hardcode in scripts

### Rate Limits
- **Free Tier:** 500 images/month
- **Monitor usage:** https://siliconflow.cn/account/usage
- **Tip:** Use smaller sizes (512x512) for testing, full size (1024x1024) for final

### File Organization
- ✅ Use descriptive filenames (`wood-oak-ai.jpg`, not `image1.jpg`)
- ✅ Organize by type (`textures/`, `backgrounds/`, `sprites/`)
- ✅ Add `-ai` suffix to distinguish from stock photos

---

## 🛠️ Troubleshooting

### Common Issues

**Issue: "401 Unauthorized"**
```
Solution: Check API key
$env:SILICON_FLOW_API_KEY  # Should show your key
```

**Issue: "Rate limit exceeded"**
```
Solution: Check usage dashboard
https://siliconflow.cn/account/usage
Wait until next month or upgrade plan
```

**Issue: "Image quality is poor"**
```
Solution: Improve prompt
- Add "4K", "high detail", "realistic"
- Be more specific about materials/colors
- Try FLUX.1-dev for higher quality
```

**Issue: "Texture is not seamless"**
```
Solution: Add "seamless" or "tileable" to prompt
Example: "seamless brick wall texture, tileable, 4K"
```

---

## 🔗 Related Skills

- `@[skills/image-asset-downloader]` - Download stock photos
- `@[skills/user-profile]` - Silicon Flow API configuration
- `@[skills/clean-code]` - Code quality standards

---

## 📝 Quick Reference

### Most Common Commands

```powershell
# Generate texture
Generate-AIImage -Prompt "wood grain texture, seamless" -OutputFile "textures/wood.jpg"

# Generate background
Generate-AIImage -Prompt "space nebula, purple, 4K" -OutputFile "backgrounds/space.jpg" -Size "1920x1080"

# Generate 3 variations
Generate-ImageVariations -BasePrompt "brick wall texture" -Count 3 -OutputDir "textures" -Prefix "brick"

# High-quality generation (slower)
Generate-AIImage -Prompt "detailed landscape" -OutputFile "images/landscape.jpg" -Model "black-forest-labs/FLUX.1-dev" -Steps 20
```

---

**Last Updated:** 2026-01-27  
**Priority:** P1 (Workflow Acceleration)  
**Trigger:** `generate image`, `create texture`, `make background`, `generate sprite`
