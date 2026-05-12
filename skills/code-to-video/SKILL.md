---
name: Code-to-Video Tutorial Generator
description: Automatically generate tutorial videos from code files with browser recording, AI narration, and multi-scene composition. Perfect for creating educational content quickly.
trigger: "create tutorial video", "generate demo video", "make walkthrough video"
priority: P1
---

# Code-to-Video Tutorial Generator

> **Purpose:** Automatically generate professional tutorial videos from code files. Combines browser recording (Playwright), AI narration (MOSS-TTSD), and video editing (FFmpeg) into a single workflow. Perfect for creating educational content for students.

---

## 🎯 Use Cases

### When to Use This Skill

**Trigger Phrases:**
- "Create tutorial video for solar-system.html"
- "Generate demo video for this animation"
- "Make a walkthrough video in Chinese"
- "Create 60-second tutorial video"

**Primary Use:**
- Tutorial videos for students (before/after class)
- Demo videos for social media
- Code walkthroughs with narration
- Educational content creation
- Portfolio showcase videos

---

## 🔑 Prerequisites

### Required Tools

| Tool | Purpose | Status |
|------|---------|--------|
| **Playwright** | Browser recording | ⚠️ Needs local install |
| **FFmpeg** | Video editing | ✅ Globally installed |
| **MOSS-TTSD** | AI narration | ✅ API configured |
| **Node.js** | Playwright runtime | ✅ Required |

### Environment Variables

- `SILICON_FLOW_API_KEY` - Already configured for MOSS-TTSD narration

---

## 🚀 First-Time Setup

### ⚠️ IMPORTANT: Install Playwright Locally

**When you copy the `.agent` folder to a new project, you MUST install Playwright locally in that project.**

```powershell
# Navigate to your project directory
cd "path/to/your/project"

# Install Playwright locally
npm init -y
npm install playwright

# Install Chromium browser
npx playwright install chromium
```

**Why local installation?**
- Playwright modules are NOT included in the `.agent` folder
- Each project needs its own Playwright installation
- Takes ~30 seconds, only needed once per project

### Verify Installation

```powershell
# Check Playwright is installed
node -e "console.log(require('playwright').chromium)"

# Should output: [object Object]
# If error: "Cannot find module 'playwright'" → Run npm install playwright
```

---

## 💻 Quick Start

### One-Command Video Generation

```powershell
Generate-CodeVideo -File "joe_daisy_animations.html" -Language "en" -Duration 45
```

**Output:**
- `videos/joe_daisy_animations-tutorial.mp4`
- Title screen + Browser demo + Narration + Closing screen

---

## 📋 Main Function: Generate-CodeVideo

### Full Syntax

```powershell
Generate-CodeVideo `
    -File "path/to/file.html" `
    -Language "en" `
    -Duration 60 `
    -OutputDir "videos" `
    -Title "Custom Title" `
    -Voice "fnlp/MOSS-TTSD-v0.5:alex" `
    -IncludeCode $true `
    -TextOverlays $true
```

### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `File` | string | **Required** | Path to HTML/JS file to demo |
| `Language` | string | `"en"` | Narration language (`"en"` or `"cn"`) |
| `Duration` | int | `60` | Target video length (seconds) |
| `OutputDir` | string | `"videos"` | Output directory |
| `Title` | string | Auto-generated | Custom title for video |
| `Voice` | string | `alex` (en) / `anna` (cn) | MOSS-TTSD voice |
| `IncludeCode` | bool | `$false` | Show code alongside demo |
| `TextOverlays` | bool | `$true` | Add feature highlights |

---

## 🎬 Video Structure

### Default Multi-Scene Layout

```
[0:00-0:03] Title Screen
    ↓ "Project Name"
    ↓ Subtitle/description
    
[0:03-0:50] Browser Demo + Narration
    ↓ Live recording with Playwright
    ↓ Text overlays highlighting features
    ↓ AI-generated narration
    
[0:50-0:60] Closing Screen
    ↓ "Thanks for watching!"
    ↓ Optional: GitHub link, website
```

---

## 🚀 Workflow Steps

### What Happens When You Run Generate-CodeVideo

```
1. Analyze Code
   ↓ AI reads your code
   ↓ Identifies key features
   ↓ Generates narration script
   
2. Generate Narration
   ↓ MOSS-TTSD creates voiceover
   ↓ Saves to temp/narration.mp3
   
3. Create Title Screen
   ↓ FFmpeg generates title.mp4
   ↓ Project name + description
   
4. Record Browser Demo
   ↓ Playwright launches browser
   ↓ Loads your HTML file
   ↓ Simulates user interactions
   ↓ Records video with text overlays
   
5. Create Closing Screen
   ↓ FFmpeg generates closing.mp4
   ↓ "Thanks for watching" message
   
6. Combine Everything
   ↓ FFmpeg concatenates:
   ↓ title.mp4 + demo.webm + closing.mp4
   ↓ Adds narration audio
   ↓ Outputs final video
```

---

## 📝 Example Usage

### Example 1: Simple English Tutorial

```powershell
Generate-CodeVideo `
    -File "solar-system.html" `
    -Language "en" `
    -Duration 45
```

**Output:** `videos/solar-system-tutorial.mp4`

**Narration (auto-generated):**
> "This is a solar system simulation built with Three.js. Click and drag to rotate the view. Watch as the planets orbit around the sun. Use the mouse wheel to zoom in and out."

---

### Example 2: Chinese Tutorial with Custom Title

```powershell
Generate-CodeVideo `
    -File "daisy-meadow.html" `
    -Language "cn" `
    -Duration 60 `
    -Title "雏菊草地动画" `
    -Voice "fnlp/MOSS-TTSD-v0.5:anna"
```

**Output:** `videos/daisy-meadow-tutorial.mp4`

**Narration (auto-generated in Chinese):**
> "这是一个雏菊草地动画。点击任意位置种植雏菊。观察它生长出叶子和花瓣。微风使花朵自然摇摆。"

---

### Example 3: Bilingual Video (Two Versions)

```powershell
# Generate English version
Generate-CodeVideo -File "game.html" -Language "en" -Duration 60

# Generate Chinese version
Generate-CodeVideo -File "game.html" -Language "cn" -Duration 60
```

**Outputs:**
- `videos/game-tutorial-en.mp4`
- `videos/game-tutorial-cn.mp4`

---

## 🎨 Customization Options

### Custom Narration Script

```powershell
# Instead of auto-generated script, provide your own
$customScript = @"
Welcome to this Three.js tutorial.
In this demo, you'll see a rotating cube.
Click to change colors.
Press space to pause the animation.
"@

Generate-CodeVideo `
    -File "cube.html" `
    -Language "en" `
    -CustomScript $customScript
```

---

### Custom Interactions (Playwright Script)

```powershell
# Provide custom Playwright script for complex interactions
Generate-CodeVideo `
    -File "game.html" `
    -Language "en" `
    -InteractionScript "scripts/game-demo-interactions.js"
```

**Example interaction script:**
```javascript
// scripts/game-demo-interactions.js
await page.goto('http://localhost:8080/game.html');
await page.waitForTimeout(1000);

// Click start button
await page.click('#start-button');
await page.waitForTimeout(2000);

// Simulate gameplay
await page.keyboard.press('ArrowUp');
await page.waitForTimeout(1000);
await page.keyboard.press('Space');
await page.waitForTimeout(3000);
```

---

### Text Overlay Customization

```powershell
# Define custom text overlays
$overlays = @(
    @{time=2; text="Click to plant daisies"},
    @{time=5; text="Watch them grow"},
    @{time=8; text="Gentle breeze animation"}
)

Generate-CodeVideo `
    -File "daisy.html" `
    -Language "en" `
    -Overlays $overlays
```

---

## 🎯 AI Assistant Workflow

### When User Says: "Create tutorial video for solar-system.html"

**Step 1: Analyze Code**
```powershell
# Read the HTML file
$code = Get-Content "solar-system.html" -Raw

# Use AI to analyze and generate script
$script = Invoke-AIAnalysis -Code $code -Language "en"
```

**Step 2: Generate Narration**
```powershell
Generate-AIAudio `
    -Text $script `
    -OutputFile "temp/narration.mp3" `
    -Voice "fnlp/MOSS-TTSD-v0.5:alex"
```

**Step 3: Create Scenes**
```powershell
# Title screen
Create-TitleScreen -Title "Solar System Simulation" -Output "temp/title.mp4"

# Record browser demo
Record-BrowserDemo -File "solar-system.html" -Output "temp/demo.webm"

# Closing screen
Create-ClosingScreen -Output "temp/closing.mp4"
```

**Step 4: Combine**
```powershell
Combine-VideoScenes `
    -Scenes @("temp/title.mp4", "temp/demo.webm", "temp/closing.mp4") `
    -Audio "temp/narration.mp3" `
    -Output "videos/solar-system-tutorial.mp4"
```

**Step 5: Report**
```
✅ Video created: videos/solar-system-tutorial.mp4
📹 Duration: 45 seconds
🎙️ Narration: English (alex voice)
💾 File size: 1.2 MB
```

---

## 📁 Recommended Folder Structure

```
project/
├── videos/                    ← Generated tutorial videos
│   ├── solar-system-tutorial-en.mp4
│   ├── solar-system-tutorial-cn.mp4
│   └── daisy-meadow-tutorial.mp4
├── temp/                      ← Temporary files (auto-cleaned)
│   ├── narration.mp3
│   ├── title.mp4
│   ├── demo.webm
│   └── closing.mp4
└── scripts/                   ← Custom interaction scripts
    └── game-demo-interactions.js
```

---

## 🛠️ Advanced Features

### Batch Video Generation

```powershell
# Generate videos for all HTML files in a directory
$files = Get-ChildItem "demos/*.html"

foreach ($file in $files) {
    Generate-CodeVideo `
        -File $file.FullName `
        -Language "en" `
        -Duration 60
    
    Write-Host "✅ Generated: $($file.BaseName)-tutorial.mp4"
}
```

---

### Side-by-Side Code + Demo

```powershell
Generate-CodeVideo `
    -File "animation.html" `
    -Language "en" `
    -IncludeCode $true `
    -CodePosition "left"  # or "right"
```

**Output:** Split screen with code on left, running demo on right

---

### Custom Branding

```powershell
Generate-CodeVideo `
    -File "game.html" `
    -Language "en" `
    -TitleTemplate "templates/branded-title.mp4" `
    -ClosingTemplate "templates/branded-closing.mp4" `
    -Watermark "logo.png"
```

---

## 🔐 Best Practices

### Video Quality

**Recommended Settings:**
- **Resolution:** 1920x1080 (Full HD)
- **Frame Rate:** 25 fps
- **Bitrate:** 400-600 kbps (good quality, small file)
- **Audio:** AAC, 24000 Hz, mono

### Performance Tips

1. **Keep videos short** (30-60 seconds)
   - Easier to watch
   - Smaller file sizes
   - Faster generation

2. **Use text overlays** instead of long narration
   - More engaging
   - Works without sound
   - Easier to localize

3. **Batch generate** during off-hours
   - Each video takes 30-60 seconds to create
   - Run overnight for large batches

### File Organization

- ✅ Use descriptive names (`solar-system-tutorial-en.mp4`)
- ✅ Include language code (`-en`, `-cn`)
- ✅ Organize by project (`videos/solar-system/`, `videos/games/`)
- ✅ Clean up temp files after generation

---

## 🔗 Integration with Other Skills

### Works With

1. **`@[skills/ai-audio-generator]`**
   - Generates narration voiceovers
   - Supports bilingual content

2. **`@[skills/ai-image-generator]`**
   - Create custom title screen backgrounds
   - Generate thumbnails

3. **`@[skills/ai-video-generator]`**
   - Add animated backgrounds
   - Create visual effects

### Example: Complete Workflow

```powershell
# 1. Generate background image
Generate-AIImage `
    -Prompt "space nebula background, dark blue and purple" `
    -OutputFile "temp/background.jpg"

# 2. Generate tutorial video
Generate-CodeVideo `
    -File "solar-system.html" `
    -Language "en" `
    -BackgroundImage "temp/background.jpg"

# 3. Generate thumbnail
Generate-AIImage `
    -Prompt "solar system thumbnail, planets orbiting sun" `
    -OutputFile "videos/solar-system-thumbnail.jpg"
```

---

## 📊 Typical Generation Times

| Video Length | Generation Time | File Size |
|--------------|----------------|-----------|
| 30 seconds | ~30 seconds | 300-500 KB |
| 60 seconds | ~45 seconds | 600-800 KB |
| 90 seconds | ~60 seconds | 900 KB-1.2 MB |

**Breakdown:**
- Narration generation: 3-5 seconds
- Browser recording: 15-30 seconds (depends on video length)
- Video assembly: 5-10 seconds

---

## 🛠️ Troubleshooting

### Common Issues

**Issue: "Browser recording is blank"**
```
Solution: Make sure local server is running
Start-Process powershell -ArgumentList "-Command", "python -m http.server 8080"
```

**Issue: "No audio in final video"**
```
Solution: Check narration was generated
Get-Item "temp/narration.mp3"  # Should exist and be > 0 KB
```

**Issue: "Video generation is slow"**
```
Solution: 
- Reduce video duration (-Duration 30)
- Disable text overlays (-TextOverlays $false)
- Use simpler interactions
```

**Issue: "Text overlays not appearing"**
```
Solution: Increase overlay duration in Playwright script
await page.waitForTimeout(2000);  # Show overlay for 2 seconds
```

---

## 📝 Quick Reference

### Most Common Commands

```powershell
# Simple English tutorial
Generate-CodeVideo -File "demo.html" -Language "en"

# Chinese tutorial
Generate-CodeVideo -File "demo.html" -Language "cn"

# Custom duration
Generate-CodeVideo -File "demo.html" -Duration 90

# Bilingual (generate both)
Generate-CodeVideo -File "demo.html" -Language "en"
Generate-CodeVideo -File "demo.html" -Language "cn"

# Batch generation
Get-ChildItem "*.html" | ForEach-Object {
    Generate-CodeVideo -File $_.FullName -Language "en"
}
```

---

## 🎓 Educational Use Cases

### For Students (Before Class)

```powershell
# Create preview video
Generate-CodeVideo `
    -File "lesson-01-intro.html" `
    -Language "cn" `
    -Duration 30 `
    -Title "课前预习：Three.js 基础"
```

### For Students (After Class)

```powershell
# Create review video
Generate-CodeVideo `
    -File "lesson-01-complete.html" `
    -Language "cn" `
    -Duration 60 `
    -Title "课后复习：完整代码讲解"
```

### For Social Media

```powershell
# Create short showcase video
Generate-CodeVideo `
    -File "student-project.html" `
    -Language "en" `
    -Duration 30 `
    -Title "Student Project Showcase"
```

---

**Last Updated:** 2026-01-27  
**Priority:** P1 (Educational Content Creation)  
**Trigger:** `create tutorial video`, `generate demo video`, `make walkthrough video`  
**Dependencies:** Playwright, FFmpeg, MOSS-TTSD API
