# Code-to-Video Quick Reference

## ⚠️ First-Time Setup

```powershell
# Install Playwright locally (once per project)
npm init -y
npm install playwright
npx playwright install chromium
```

---

## 🚀 Quick Start

```powershell
# Load the script
. .agent/skills/code-to-video/scripts/Generate-CodeVideo.ps1

# Generate video (simplest)
Generate-CodeVideo -File "demo.html" -Language "en"
```

---

## 📋 Common Commands

### English Tutorial
```powershell
Generate-CodeVideo -File "solar-system.html" -Language "en"
```

### Chinese Tutorial
```powershell
Generate-CodeVideo -File "solar-system.html" -Language "cn"
```

### Custom Duration
```powershell
Generate-CodeVideo -File "demo.html" -Duration 90
```

### Bilingual (Both Versions)
```powershell
Generate-CodeVideo -File "demo.html" -Language "en"
Generate-CodeVideo -File "demo.html" -Language "cn"
```

---

## 🎯 Parameters

| Parameter | Default | Example |
|-----------|---------|---------|
| `-File` | **Required** | `"demo.html"` |
| `-Language` | `"en"` | `"en"` or `"cn"` |
| `-Duration` | `60` | `30`, `60`, `90` |
| `-OutputDir` | `"videos"` | `"tutorials"` |
| `-Title` | Auto | `"My Project"` |
| `-Voice` | Auto | `"fnlp/MOSS-TTSD-v0.5:alex"` |

---

## 📁 Output

**File naming:**
- `videos/{filename}-tutorial-en.mp4`
- `videos/{filename}-tutorial-cn.mp4`

**Video structure:**
1. Title screen (3s)
2. Browser demo (customizable)
3. Closing screen (2s)
4. Voiceover narration throughout

---

## 🎙️ Available Voices

**English:**
- `alex` (male, default)
- `benjamin` (male, professional)
- `david` (male, conversational)

**Chinese:**
- `anna` (female, default)
- `bella` (female, friendly)
- `claire` (female, educational)

---

## 🛠️ Troubleshooting

**No audio?**
- Check: `temp/narration.mp3` exists
- Audio is boosted 3x by default

**Recording failed?**
- Ensure port 8080 is available
- Check file path is correct

**Slow generation?**
- Reduce duration: `-Duration 30`
- Close other applications

---

## 📝 Example Workflow

```powershell
# 1. Load script
. .agent/skills/code-to-video/scripts/Generate-CodeVideo.ps1

# 2. Generate English version
Generate-CodeVideo -File "joe_daisy_animations.html" -Language "en" -Duration 45

# 3. Generate Chinese version
Generate-CodeVideo -File "joe_daisy_animations.html" -Language "cn" -Duration 45

# 4. Check output
Get-ChildItem videos/*.mp4
```

---

**Created:** 2026-01-27  
**Status:** ✅ Production Ready
