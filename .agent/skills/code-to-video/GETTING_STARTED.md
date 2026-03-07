# 🚀 Quick Start: Generate Your First Tutorial Video

## ⚠️ First-Time Setup (Required)

**Before using this skill in a new project, install Playwright locally:**

```powershell
# In your project directory
npm init -y
npm install playwright
npx playwright install chromium
```

**Why?** Playwright modules are NOT included in `.agent` folder. Takes ~30 seconds, only needed once per project.

---

## Step 1: Load the Script

```powershell
. .agent/skills/code-to-video/scripts/Generate-CodeVideo.ps1
```

## Step 2: Generate a Video

```powershell
Generate-CodeVideo -File "joe_daisy_animations.html" -Language "en" -Duration 45
```

## Step 3: Check Output

```powershell
Get-Item videos/joe_daisy_animations-tutorial-en.mp4
```

---

## 🎯 What You'll Get

**Video Structure:**
- 0:00-0:03 → Title screen
- 0:03-0:45 → Live browser demo with automated interactions
- 0:45-0:47 → Closing screen
- Throughout → AI-generated voiceover narration

**File:** `videos/joe_daisy_animations-tutorial-en.mp4`

---

## 🌐 Generate Bilingual Versions

```powershell
# English version
Generate-CodeVideo -File "demo.html" -Language "en"

# Chinese version
Generate-CodeVideo -File "demo.html" -Language "cn"
```

---

## 🎙️ Change Voice

```powershell
# Male voices
Generate-CodeVideo -File "demo.html" -Voice "fnlp/MOSS-TTSD-v0.5:alex"
Generate-CodeVideo -File "demo.html" -Voice "fnlp/MOSS-TTSD-v0.5:benjamin"
Generate-CodeVideo -File "demo.html" -Voice "fnlp/MOSS-TTSD-v0.5:david"

# Female voices
Generate-CodeVideo -File "demo.html" -Voice "fnlp/MOSS-TTSD-v0.5:anna"
Generate-CodeVideo -File "demo.html" -Voice "fnlp/MOSS-TTSD-v0.5:bella"
Generate-CodeVideo -File "demo.html" -Voice "fnlp/MOSS-TTSD-v0.5:claire"
```

---

## ⏱️ Adjust Duration

```powershell
# Short (30 seconds)
Generate-CodeVideo -File "demo.html" -Duration 30

# Medium (60 seconds) - default
Generate-CodeVideo -File "demo.html" -Duration 60

# Long (90 seconds)
Generate-CodeVideo -File "demo.html" -Duration 90
```

---

## 📝 Custom Title

```powershell
Generate-CodeVideo -File "demo.html" -Title "My Amazing Project"
```

---

## 🎬 Batch Generate

```powershell
# Generate videos for all HTML files
Get-ChildItem "*.html" | ForEach-Object {
    Generate-CodeVideo -File $_.FullName -Language "en"
}
```

---

## 🛠️ Troubleshooting

**No audio?**
- The audio is boosted 3x by default
- Check your system volume
- Try `final-demo-loud.mp4` in demo-video folder

**Recording failed?**
- Make sure port 8080 is available
- Close other applications using the port

**Slow generation?**
- Reduce duration: `-Duration 30`
- Close browser windows

---

## 📚 Full Documentation

- **Complete Guide:** `.agent/skills/code-to-video/SKILL.md`
- **Quick Reference:** `.agent/skills/code-to-video/QUICK_REFERENCE.md`
- **Session Summary:** `session_summary.md` (artifact)

---

**Ready to create tutorial videos in seconds!** 🎉
