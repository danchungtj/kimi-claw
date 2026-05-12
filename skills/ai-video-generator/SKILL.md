---
name: AI Video Generator
description: Generate short video clips and animations using Silicon Flow's Wan2.2 models. Perfect for animated backgrounds, effects, and visual demonstrations.
trigger: "generate video", "create animation", "make video clip"
priority: P1
---

# AI Video Generator

> **Purpose:** Generate short video clips and animations using AI (Silicon Flow Wan2.2). Perfect for animated backgrounds, visual effects, rotating objects, and dynamic demonstrations. Works 100% in China without VPN.

---

## 🎯 Use Cases

### When to Use This Skill

**Trigger Phrases:**
- "Generate a rotating planet animation"
- "Create a fire effect video"
- "Make a water ripple animation"
- "Generate clouds moving video"
- "Create a space background animation"

**Primary Use:**
- Animated backgrounds for games
- Visual effects (fire, water, smoke)
- Rotating object demonstrations
- Dynamic textures for Three.js
- Tutorial demonstrations

---

## 🔑 API Configuration

### Silicon Flow Video Generation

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

| Model | Type | Duration | Quality | Speed | Cost |
|-------|------|----------|---------|-------|------|
| **Wan-AI/Wan2.2-T2V-A14B** | Text-to-Video | 5s | ⭐⭐⭐⭐ | Slow (60-90s) | Free tier |
| **Wan-AI/Wan2.2-I2V-A14B** | Image-to-Video | 5s | ⭐⭐⭐⭐⭐ | Slow (60-90s) | Free tier |

**Free Tier:** 50 videos/month

**Output:** MP4 video, 5 seconds, various resolutions

---

## 💻 Implementation Patterns

### PowerShell Commands (Windows)

#### 1. Generate Text-to-Video

```powershell
# Set API key
$apiKey = $env:SILICON_FLOW_API_KEY

# Generate video from text prompt
$body = @{
    model = "Wan-AI/Wan2.2-T2V-A14B"
    prompt = "A rotating Mars planet in space, realistic, 4K"
    image_size = "1280x720"
    num_inference_steps = 50
} | ConvertTo-Json

Write-Host "🎬 Generating video (this takes 60-90 seconds)..."

$response = Invoke-RestMethod -Uri "https://api.siliconflow.cn/v1/video/generations" `
    -Method POST `
    -Headers @{
        "Authorization" = "Bearer $apiKey"
        "Content-Type" = "application/json"
    } `
    -Body $body

# Download generated video
$videoUrl = $response.videos[0].url
$filename = "videos/mars-rotation.mp4"
Invoke-WebRequest -Uri $videoUrl -OutFile $filename

Write-Host "✅ Generated: $filename"
Write-Host "🎬 Prompt: A rotating Mars planet in space"
```

---

#### 2. Generate Video Function

```powershell
function Generate-AIVideo {
    param(
        [string]$Prompt,
        [string]$OutputFile = "videos/generated.mp4",
        [string]$Size = "1280x720",
        [string]$Model = "Wan-AI/Wan2.2-T2V-A14B",
        [int]$Steps = 50,
        [string]$ImagePath = $null  # For Image-to-Video
    )
    
    # Create output directory if needed
    $dir = Split-Path $OutputFile -Parent
    if (!(Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
    }
    
    $apiKey = $env:SILICON_FLOW_API_KEY
    
    # Build request body
    $body = @{
        model = $Model
        prompt = $Prompt
        image_size = $Size
        num_inference_steps = $Steps
    }
    
    # If image path provided, use Image-to-Video model
    if ($ImagePath) {
        $Model = "Wan-AI/Wan2.2-I2V-A14B"
        $body.model = $Model
        
        # Convert image to base64
        $imageBytes = [System.IO.File]::ReadAllBytes($ImagePath)
        $imageBase64 = [System.Convert]::ToBase64String($imageBytes)
        $body.image = "data:image/jpeg;base64,$imageBase64"
    }
    
    $bodyJson = $body | ConvertTo-Json
    
    Write-Host "🎬 Generating video..."
    Write-Host "📝 Prompt: $Prompt"
    Write-Host "⚙️ Model: $Model"
    Write-Host "⏱️ Estimated time: 60-90 seconds"
    Write-Host ""
    
    $response = Invoke-RestMethod -Uri "https://api.siliconflow.cn/v1/video/generations" `
        -Method POST `
        -Headers @{
            "Authorization" = "Bearer $apiKey"
            "Content-Type" = "application/json"
        } `
        -Body $bodyJson
    
    # Download video
    $videoUrl = $response.videos[0].url
    Invoke-WebRequest -Uri $videoUrl -OutFile $OutputFile
    
    $fileSize = (Get-Item $OutputFile).Length / 1MB
    Write-Host "✅ Generated: $OutputFile ($([math]::Round($fileSize, 2)) MB)"
    Write-Host "⏱️ Duration: 5 seconds"
}

# Usage examples:
# Generate-AIVideo -Prompt "rotating Earth planet in space" -OutputFile "videos/earth-rotation.mp4"
# Generate-AIVideo -Prompt "fire burning, realistic flames" -OutputFile "videos/fire-effect.mp4"
# Generate-AIVideo -Prompt "water ripples, calm lake" -OutputFile "videos/water-ripple.mp4" -ImagePath "images/lake.jpg"
```

---

#### 3. Image-to-Video (Animate Existing Image)

```powershell
function Animate-Image {
    param(
        [string]$ImagePath,
        [string]$MotionPrompt,
        [string]$OutputFile
    )
    
    if (!(Test-Path $ImagePath)) {
        Write-Error "Image not found: $ImagePath"
        return
    }
    
    Generate-AIVideo `
        -Prompt $MotionPrompt `
        -OutputFile $OutputFile `
        -ImagePath $ImagePath `
        -Model "Wan-AI/Wan2.2-I2V-A14B"
}

# Usage:
# Animate-Image -ImagePath "images/planet.jpg" -MotionPrompt "slowly rotating clockwise" -OutputFile "videos/planet-animated.mp4"
```

---

## 🎬 Prompt Engineering Guide

### Text-to-Video Prompts

**Good Prompts:**
```
✅ "A rotating Mars planet in space, realistic, 4K, slow rotation"
✅ "Fire burning, realistic flames, orange and red, close-up"
✅ "Water ripples spreading, calm lake, top-down view"
✅ "Clouds moving slowly, white fluffy clouds, blue sky"
✅ "Smoke rising, gray smoke, dark background, realistic"
```

**Keywords to Include:**
- **Motion description** (rotating, moving, burning, flowing, etc.)
- **Speed** (slowly, quickly, gently, etc.)
- **View angle** (top-down, close-up, side view, etc.)
- **Quality** (realistic, 4K, high detail, etc.)
- **Colors** (orange flames, blue sky, etc.)

---

### Image-to-Video Motion Prompts

**Good Motion Prompts:**
```
✅ "slowly rotating clockwise"
✅ "gently swaying in the wind"
✅ "water flowing downward"
✅ "clouds drifting left to right"
✅ "flames flickering and dancing"
```

**Focus on:**
- Direction (clockwise, left to right, upward, etc.)
- Speed (slowly, gently, quickly, etc.)
- Type of motion (rotating, swaying, flowing, etc.)

---

## 📁 Recommended Folder Structure

```
project/
├── videos/
│   ├── backgrounds/    ← Animated backgrounds (space, clouds, water)
│   │   ├── space-stars.mp4
│   │   └── clouds-moving.mp4
│   ├── effects/        ← Visual effects (fire, smoke, explosions)
│   │   ├── fire-burning.mp4
│   │   └── smoke-rising.mp4
│   ├── demos/          ← Demonstrations, tutorials
│   │   └── planet-rotation.mp4
│   └── generated/      ← Temporary/experimental videos
```

---

## 🚀 Common Use Cases

### Rotating Planet Animation

```powershell
# Generate rotating planet videos for solar system
$planets = @(
    @{name="earth"; prompt="Earth planet rotating slowly in space, realistic, 4K, blue and green"},
    @{name="mars"; prompt="Mars planet rotating slowly in space, realistic, 4K, red surface"},
    @{name="jupiter"; prompt="Jupiter planet rotating slowly in space, realistic, 4K, great red spot visible"}
)

foreach ($planet in $planets) {
    Generate-AIVideo `
        -Prompt $planet.prompt `
        -OutputFile "videos/planets/$($planet.name)-rotation.mp4"
    
    Write-Host ""
    Start-Sleep -Seconds 5  # Wait between generations
}
```

---

### Visual Effects Pack

```powershell
# Generate common visual effects
$effects = @(
    @{name="fire"; prompt="fire burning, realistic flames, orange and red, close-up, 4K"},
    @{name="water"; prompt="water ripples spreading, calm lake, top-down view, realistic"},
    @{name="smoke"; prompt="smoke rising slowly, gray smoke, dark background, realistic"},
    @{name="clouds"; prompt="white fluffy clouds moving slowly, blue sky, realistic"}
)

foreach ($effect in $effects) {
    Generate-AIVideo `
        -Prompt $effect.prompt `
        -OutputFile "videos/effects/$($effect.name).mp4"
    
    Write-Host ""
    Start-Sleep -Seconds 5
}
```

---

### Animate Static Image

```powershell
# Take a static planet image and animate it
Animate-Image `
    -ImagePath "textures/mars-8k.jpg" `
    -MotionPrompt "slowly rotating clockwise, realistic planet rotation" `
    -OutputFile "videos/mars-animated.mp4"
```

---

## 🎯 AI Assistant Workflow

### When User Says: "Generate a rotating planet animation"

**Step 1: Identify Requirements**
- Type: Animation
- Subject: Planet
- Motion: Rotating
- Output: `videos/` folder

**Step 2: Craft Prompt**
```
"Mars planet rotating slowly in space, realistic, 4K, red surface with craters"
```

**Step 3: Execute Generation**
```powershell
Generate-AIVideo `
    -Prompt "Mars planet rotating slowly in space, realistic, 4K, red surface with craters" `
    -OutputFile "videos/mars-rotation.mp4"
```

**Step 4: Report**
```
🎬 Generating video (this takes 60-90 seconds)...
✅ Generated: videos/mars-rotation.mp4 (4.2 MB)
⏱️ Duration: 5 seconds
📝 Prompt: Mars planet rotating slowly in space, realistic, 4K
```

---

### When User Says: "Create fire effect video"

**Step 1: Identify Requirements**
- Type: Visual effect
- Subject: Fire
- Output: `videos/effects/` folder

**Step 2: Execute**
```powershell
Generate-AIVideo `
    -Prompt "fire burning, realistic flames, orange and red, close-up, 4K" `
    -OutputFile "videos/effects/fire.mp4"
```

**Step 3: Report**
```
✅ Generated: videos/effects/fire.mp4
⏱️ Duration: 5 seconds
🎬 Use in game as animated texture or background effect
```

---

## 📊 Model Selection Guide

| Need | Best Model | Why |
|------|-----------|-----|
| **General animations** | Wan2.2-T2V | Text-to-Video, flexible |
| **Animate existing image** | Wan2.2-I2V | Image-to-Video, higher quality |
| **Rotating objects** | Wan2.2-T2V | Good for rotation prompts |
| **Effects (fire, water)** | Wan2.2-T2V | Realistic effects |

---

## ⚙️ Advanced Parameters

### Video Sizes

```powershell
# Common sizes
"1280x720"   # HD (recommended)
"1920x1080"  # Full HD (larger file)
"720x1280"   # Portrait/mobile
"512x512"    # Square (faster generation)
```

### Inference Steps

```powershell
num_inference_steps = 50   # Recommended (good quality)
num_inference_steps = 30   # Faster (lower quality)
num_inference_steps = 80   # Slower (higher quality)
```

---

## ⚠️ Important Limitations

### Generation Time
- **60-90 seconds** per video
- Plan accordingly for batch generation
- Use `Start-Sleep` between batch requests

### Video Duration
- **Fixed 5 seconds** per video
- Cannot generate longer videos
- Combine multiple clips if needed (use FFmpeg)

### Free Tier Limit
- **50 videos/month**
- Monitor usage carefully
- Use for final assets, not testing

---

## 🔐 Security & Best Practices

### API Key Storage
- ✅ Store in `.env` file (gitignored)
- ✅ Use `$env:SILICON_FLOW_API_KEY`
- ❌ Never hardcode in scripts

### Rate Limits
- **Free Tier:** 50 videos/month
- **Monitor usage:** https://siliconflow.cn/account/usage
- **Tip:** Test prompts with image generation first (faster, cheaper)

### File Organization
- ✅ Use descriptive filenames (`mars-rotation.mp4`, not `video1.mp4`)
- ✅ Organize by type (`backgrounds/`, `effects/`, `demos/`)
- ✅ Keep source prompts in filename or metadata

---

## 🛠️ Troubleshooting

### Common Issues

**Issue: "Generation takes too long"**
```
Solution: This is normal (60-90 seconds)
- Be patient
- Don't interrupt the process
- Use for final assets only
```

**Issue: "Video quality is poor"**
```
Solution: Improve prompt
- Add "realistic", "4K", "high detail"
- Be specific about motion and appearance
- Try Image-to-Video for higher quality
```

**Issue: "Motion is not what I expected"**
```
Solution: Refine motion description
- Be very specific: "slowly rotating clockwise"
- Specify speed: "slowly", "gently", "quickly"
- Specify direction: "left to right", "upward"
```

**Issue: "Rate limit exceeded"**
```
Solution: 
- Check usage: https://siliconflow.cn/account/usage
- Wait until next month
- Prioritize most important videos
```

---

## 🎬 Using Videos in Projects

### Three.js Video Texture

```javascript
// Use generated video as animated texture
const video = document.createElement('video');
video.src = 'videos/fire.mp4';
video.loop = true;
video.muted = true;
video.play();

const videoTexture = new THREE.VideoTexture(video);
const material = new THREE.MeshBasicMaterial({ map: videoTexture });
const geometry = new THREE.PlaneGeometry(16, 9);
const mesh = new THREE.Mesh(geometry, material);
scene.add(mesh);
```

### HTML5 Video Background

```html
<!-- Animated background -->
<video autoplay loop muted playsinline style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; z-index: -1;">
  <source src="videos/space-stars.mp4" type="video/mp4">
</video>
```

---

## 🔗 Related Skills

- `@[skills/ai-image-generator]` - Generate images (faster, for testing)
- `@[skills/ai-audio-generator]` - Generate audio
- `@[skills/user-profile]` - Silicon Flow API configuration

---

## 📝 Quick Reference

### Most Common Commands

```powershell
# Generate rotating planet
Generate-AIVideo -Prompt "Mars planet rotating slowly in space, realistic" -OutputFile "videos/mars.mp4"

# Generate fire effect
Generate-AIVideo -Prompt "fire burning, realistic flames, close-up" -OutputFile "videos/fire.mp4"

# Animate existing image
Animate-Image -ImagePath "images/planet.jpg" -MotionPrompt "slowly rotating clockwise" -OutputFile "videos/planet-animated.mp4"

# Generate with custom size
Generate-AIVideo -Prompt "clouds moving" -OutputFile "videos/clouds.mp4" -Size "1920x1080"
```

---

**Last Updated:** 2026-01-27  
**Priority:** P1 (Visual Effects)  
**Trigger:** `generate video`, `create animation`, `make video clip`  
**⚠️ Note:** Video generation takes 60-90 seconds. Use sparingly (50/month limit).
