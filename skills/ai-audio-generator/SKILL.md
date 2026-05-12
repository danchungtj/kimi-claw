---
name: AI Audio Generator
description: Generate voiceovers, narration, and text-to-speech audio using Silicon Flow's Fish Speech model. Perfect for tutorial narration, game audio, and multilingual content.
trigger: "generate audio", "create voiceover", "make narration", "text to speech"
priority: P1
---

# AI Audio Generator

> **Purpose:** Generate high-quality voiceovers and narration using AI text-to-speech (Silicon Flow MOSS-TTSD). Perfect for tutorial videos, game instructions, multilingual content, and educational materials.

---

## 🎯 Use Cases

### When to Use This Skill

**Trigger Phrases:**
- "Generate narration for this tutorial"
- "Create a countdown voice (3, 2, 1, Go!)"
- "Make game instructions audio"
- "Generate voiceover in Chinese and English"
- "Create welcome message audio"

**Primary Use:**
- Tutorial narration
- Game audio (instructions, countdowns, announcements)
- Educational content (bilingual explanations)
- UI feedback sounds (verbal confirmations)
- Accessibility (screen reader content)
- Video tutorial voiceovers

---

## 🔑 API Configuration

### Silicon Flow Text-to-Speech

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

**Available Model:**

| Model | Languages | Quality | Speed | Cost |
|-------|-----------|---------|-------|------|
| **fnlp/MOSS-TTSD-v0.5** | Chinese, English (bilingual) | ⭐⭐⭐⭐ | Fast (2-5s) | Free tier |

**Free Tier:** Included in 20M tokens/month (shared with chat/vision)

**Supported Languages:**
- 🇨🇳 Chinese (Mandarin)
- 🇺🇸 English
- Bilingual (mixed Chinese/English)

---

## 💻 Implementation Patterns

### PowerShell Commands (Windows)

#### 1. Generate Simple TTS Audio

```powershell
# Set API key
$apiKey = $env:SILICON_FLOW_API_KEY

# Text to convert
$text = "Welcome to the solar system simulation. Use arrow keys to navigate."

# Generate audio
$body = @{
    model = "fnlp/MOSS-TTSD-v0.5"
    input = $text
    voice = "fnlp/MOSS-TTSD-v0.5:alex"
    stream = $false
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "https://api.siliconflow.cn/v1/audio/speech" `
    -Method POST `
    -Headers @{
        "Authorization" = "Bearer $apiKey"
        "Content-Type" = "application/json"
    } `
    -Body $body `
    -OutFile $filename

Write-Host "✅ Generated: $filename"

Write-Host "✅ Generated: $filename"
Write-Host "🎙️ Text: $text"
```

---

#### 2. Generate Audio Function

```powershell
function Generate-AIAudio {
    param(
        [string]$Text,
        [string]$OutputFile = "audio/speech.mp3",
        [string]$Voice = "fnlp/MOSS-TTSD-v0.5:alex",
        [string]$Model = "fnlp/MOSS-TTSD-v0.5"
    )
    
    # Create output directory if needed
    $dir = Split-Path $OutputFile -Parent
    if (!(Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
    }
    
    $apiKey = $env:SILICON_FLOW_API_KEY
    
    $body = @{
        model = $Model
        input = $Text
        voice = $Voice
        stream = $false
    } | ConvertTo-Json
    
    Write-Host "🎙️ Generating audio..."
    Write-Host "📝 Text: $Text"
    Write-Host "🌐 Voice: $Voice"
    
    Invoke-RestMethod -Uri "https://api.siliconflow.cn/v1/audio/speech" `
        -Method POST `
        -Headers @{
            "Authorization" = "Bearer $apiKey"
            "Content-Type" = "application/json"
        } `
        -Body $body `
        -OutFile $OutputFile
    
    $fileSize = (Get-Item $OutputFile).Length / 1KB
    Write-Host "✅ Generated: $OutputFile ($([math]::Round($fileSize, 2)) KB)"
}

# Usage examples:
# Generate-AIAudio -Text "Welcome to the game!" -OutputFile "audio/welcome.mp3"
# Generate-AIAudio -Text "欢迎来到太阳系模拟器" -OutputFile "audio/welcome-cn.mp3" -Voice "fnlp/MOSS-TTSD-v0.5:anna"
```

---

#### 3. Batch Generate Multiple Audio Files

```powershell
function Generate-AudioBatch {
    param(
        [hashtable[]]$Scripts,
        [string]$OutputDir = "audio",
        [string]$Voice = "en-US"
    )
    
    if (!(Test-Path $OutputDir)) {
        New-Item -ItemType Directory -Path $OutputDir -Force | Out-Null
    }
    
    foreach ($script in $Scripts) {
        $filename = "$OutputDir/$($script.name).mp3"
        Generate-AIAudio -Text $script.text -OutputFile $filename -Voice $Voice
        Write-Host ""
    }
    
    Write-Host "✅ Generated $($Scripts.Count) audio files in $OutputDir/"
}

# Usage:
# $gameAudio = @(
#     @{name="welcome"; text="Welcome to the game!"},
#     @{name="start"; text="3, 2, 1, Go!"},
#     @{name="gameover"; text="Game Over. Try again!"},
#     @{name="victory"; text="Congratulations! You won!"}
# )
# Generate-AudioBatch -Scripts $gameAudio -OutputDir "audio/game" -Voice "en-US"
```

---

#### 4. Bilingual Audio Generation

```powershell
function Generate-BilingualAudio {
    param(
        [string]$EnglishText,
        [string]$ChineseText,
        [string]$BaseName,
        [string]$OutputDir = "audio"
    )
    
    # Generate English version
    Generate-AIAudio `
        -Text $EnglishText `
        -OutputFile "$OutputDir/$BaseName-en.mp3" `
        -Voice "en-US"
    
    # Generate Chinese version
    Generate-AIAudio `
        -Text $ChineseText `
        -OutputFile "$OutputDir/$BaseName-cn.mp3" `
        -Voice "zh-CN"
    
    Write-Host "✅ Generated bilingual audio: $BaseName-en.mp3, $BaseName-cn.mp3"
}

# Usage:
# Generate-BilingualAudio `
#     -EnglishText "Welcome to the solar system simulation" `
#     -ChineseText "欢迎来到太阳系模拟器" `
#     -BaseName "welcome" `
#     -OutputDir "audio"
```

---

## 🎙️ Voice Selection Guide

### Available Voices

| Voice Code | Language | Gender | Best For |
|------------|----------|--------|----------|
| `fnlp/MOSS-TTSD-v0.5:alex` | English/Chinese | Male | General narration, tutorials |
| `fnlp/MOSS-TTSD-v0.5:anna` | English/Chinese | Female | Formal content, education |
| `fnlp/MOSS-TTSD-v0.5:bella` | English/Chinese | Female | Friendly, casual content |
| `fnlp/MOSS-TTSD-v0.5:benjamin` | English/Chinese | Male | Professional narration |
| `fnlp/MOSS-TTSD-v0.5:charles` | English/Chinese | Male | Deep voice, serious content |
| `fnlp/MOSS-TTSD-v0.5:claire` | English/Chinese | Female | Clear, educational |
| `fnlp/MOSS-TTSD-v0.5:david` | English/Chinese | Male | Conversational |
| `fnlp/MOSS-TTSD-v0.5:diana` | English/Chinese | Female | Warm, welcoming |

**Note:** MOSS-TTSD supports bilingual (Chinese/English) content. All voices work with both languages.

---

## 📁 Recommended Folder Structure

```
project/
├── audio/
│   ├── narration/      ← Tutorial narration, explanations
│   │   ├── intro-en.mp3
│   │   └── intro-cn.mp3
│   ├── game/           ← Game audio (instructions, feedback)
│   │   ├── welcome.mp3
│   │   ├── countdown.mp3
│   │   └── gameover.mp3
│   ├── ui/             ← UI feedback sounds
│   │   ├── click.mp3
│   │   └── success.mp3
│   └── generated/      ← Temporary/experimental audio
```

---

## 🚀 Common Use Cases

### Tutorial Narration

```powershell
# Generate tutorial narration
$tutorialScript = @"
Welcome to this Three.js tutorial. 
In this lesson, we'll learn how to create a rotating cube.
First, we'll set up the scene, camera, and renderer.
Then, we'll add a cube geometry and material.
Finally, we'll animate the cube to rotate continuously.
Let's get started!
"@

Generate-AIAudio `
    -Text $tutorialScript `
    -OutputFile "audio/narration/tutorial-intro.mp3" `
    -Voice "en-US"
```

---

### Game Audio Pack

```powershell
# Generate complete game audio pack
$gameAudio = @(
    @{name="welcome"; text="Welcome to the game!"},
    @{name="instructions"; text="Use arrow keys to move. Press space to jump."},
    @{name="countdown"; text="3, 2, 1, Go!"},
    @{name="point"; text="Point scored!"},
    @{name="gameover"; text="Game Over. Try again!"},
    @{name="victory"; text="Congratulations! You won!"},
    @{name="pause"; text="Game paused."},
    @{name="resume"; text="Resuming game."}
)

Generate-AudioBatch -Scripts $gameAudio -OutputDir "audio/game" -Voice "en-US"
```

---

### Bilingual Educational Content

```powershell
# Generate bilingual explanations
$lessons = @(
    @{
        name = "solar-system-intro"
        en = "The solar system consists of the Sun and eight planets."
        cn = "太阳系由太阳和八大行星组成。"
    },
    @{
        name = "mars-facts"
        en = "Mars is the fourth planet from the Sun and is known as the Red Planet."
        cn = "火星是距离太阳第四近的行星，被称为红色星球。"
    }
)

foreach ($lesson in $lessons) {
    Generate-BilingualAudio `
        -EnglishText $lesson.en `
        -ChineseText $lesson.cn `
        -BaseName $lesson.name `
        -OutputDir "audio/lessons"
}
```

---

### Countdown Timer

```powershell
# Generate countdown audio (10 to 1)
for ($i = 10; $i -ge 1; $i--) {
    Generate-AIAudio `
        -Text "$i" `
        -OutputFile "audio/countdown/$i.mp3" `
        -Voice "en-US"
}

# Generate "Go!"
Generate-AIAudio -Text "Go!" -OutputFile "audio/countdown/go.mp3" -Voice "en-US"
```

---

## 🎯 AI Assistant Workflow

### When User Says: "Generate narration for this tutorial"

**Step 1: Extract/Identify Text**
- Look for tutorial text in code comments, README, or user provides text

**Step 2: Determine Language**
- Default: English (`en-US`)
- If Chinese characters detected: `zh-CN`
- If user specifies: use specified language

**Step 3: Execute Generation**
```powershell
Generate-AIAudio `
    -Text "Welcome to this tutorial..." `
    -OutputFile "audio/narration/tutorial-intro.mp3" `
    -Voice "en-US"
```

**Step 4: Report**
```
✅ Generated: audio/narration/tutorial-intro.mp3
🎙️ Text: Welcome to this tutorial...
🌐 Voice: en-US
💾 File Size: 45 KB
```

---

### When User Says: "Create game audio pack"

**Step 1: Identify Common Game Audio**
- Welcome message
- Instructions
- Countdown
- Game over
- Victory
- Pause/Resume

**Step 2: Generate Batch**
```powershell
$gameAudio = @(
    @{name="welcome"; text="Welcome to the game!"},
    @{name="instructions"; text="Use arrow keys to move."},
    @{name="countdown"; text="3, 2, 1, Go!"},
    @{name="gameover"; text="Game Over!"},
    @{name="victory"; text="You won!"}
)

Generate-AudioBatch -Scripts $gameAudio -OutputDir "audio/game"
```

**Step 3: Report**
```
✅ Generated 5 audio files in audio/game/
📁 Files: welcome.mp3, instructions.mp3, countdown.mp3, gameover.mp3, victory.mp3
```

---

## 📊 Text Guidelines

### Good Text for TTS

**✅ Clear and Natural:**
```
"Welcome to the solar system simulation. Use arrow keys to navigate."
"Press space to jump. Collect coins to score points."
"Congratulations! You completed level one."
```

**❌ Avoid:**
```
"Wlcm 2 the gm!" (abbreviations)
"Press SPACEBAR to JUMP!!!" (excessive punctuation)
"You... uh... won?" (filler words, uncertainty)
```

### Punctuation for Natural Speech

```
"Hello, welcome to the game."        # Comma = short pause
"Ready? Set. Go!"                    # Period = medium pause
"Level complete! Well done!"         # Exclamation = emphasis
"Are you sure you want to quit?"     # Question = rising intonation
```

---

## ⚙️ Advanced Features

### Speed Control (Future)

```powershell
# Note: Fish Speech 1.5 doesn't support speed control yet
# Use audio editing tools if needed:
# - Audacity (free)
# - FFmpeg (command-line)
```

### Combining Multiple Audio Files

```powershell
# Use FFmpeg to concatenate audio files
# Example: Combine intro + main + outro
ffmpeg -i "concat:intro.mp3|main.mp3|outro.mp3" -acodec copy output.mp3
```

---

## 🔐 Security & Best Practices

### API Key Storage
- ✅ Store in `.env` file (gitignored)
- ✅ Use `$env:SILICON_FLOW_API_KEY`
- ❌ Never hardcode in scripts

### Rate Limits
- **Free Tier:** Included in 20M tokens/month (shared with chat/vision)
- **Monitor usage:** https://siliconflow.cn/account/usage
- **Tip:** Short audio clips use fewer tokens

### File Organization
- ✅ Use descriptive filenames (`welcome-en.mp3`, not `audio1.mp3`)
- ✅ Organize by purpose (`narration/`, `game/`, `ui/`)
- ✅ Include language code for bilingual content (`-en`, `-cn`)

---

## 🛠️ Troubleshooting

### Common Issues

**Issue: "401 Unauthorized"**
```
Solution: Check API key
$env:SILICON_FLOW_API_KEY  # Should show your key
```

**Issue: "Audio quality is poor"**
```
Solution: 
- Use clear, simple sentences
- Avoid abbreviations and slang
- Add punctuation for natural pauses
```

**Issue: "Wrong language/accent"**
```
Solution: Specify correct voice code
-Voice "zh-CN"  # Chinese
-Voice "en-US"  # English (US)
-Voice "en-GB"  # English (UK)
```

**Issue: "Audio file too large"**
```
Solution: 
- Keep text concise
- Split long narration into multiple files
- Use MP3 compression (default)
```

---

## 🔗 Related Skills

- `@[skills/ai-image-generator]` - Generate images
- `@[skills/ai-video-generator]` - Generate videos
- `@[skills/user-profile]` - Silicon Flow API configuration

---

## 📝 Quick Reference

### Most Common Commands

```powershell
# Generate simple audio
Generate-AIAudio -Text "Welcome!" -OutputFile "audio/welcome.mp3"

# Generate Chinese audio
Generate-AIAudio -Text "欢迎！" -OutputFile "audio/welcome-cn.mp3" -Voice "zh-CN"

# Generate bilingual
Generate-BilingualAudio -EnglishText "Hello" -ChineseText "你好" -BaseName "greeting"

# Generate game audio pack
$gameAudio = @(
    @{name="start"; text="3, 2, 1, Go!"},
    @{name="gameover"; text="Game Over!"}
)
Generate-AudioBatch -Scripts $gameAudio -OutputDir "audio/game"
```

---

**Last Updated:** 2026-01-27  
**Priority:** P1 (Educational Content)  
**Trigger:** `generate audio`, `create voiceover`, `make narration`, `text to speech`
