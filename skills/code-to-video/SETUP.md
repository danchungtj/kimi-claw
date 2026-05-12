# Setup Instructions for New Projects

When you copy the `.agent` folder to a new project, follow these steps:

## 1. Install Playwright (Required)

```powershell
# Navigate to your project directory
cd "path/to/your/project"

# Initialize npm (creates package.json)
npm init -y

# Install Playwright
npm install playwright

# Install Chromium browser
npx playwright install chromium
```

**Time:** ~30 seconds  
**Required:** Once per project  
**Why:** Playwright modules are NOT included in `.agent` folder

---

## 2. Verify Installation

```powershell
# Test Playwright is installed
node -e "console.log(require('playwright').chromium)"

# Expected output: [object Object]
# If error: Run npm install playwright
```

---

## 3. Copy Environment Variables

```powershell
# Copy .env.example to .env
copy .env.example .env

# Edit .env and add your API key
# SILICON_FLOW_API_KEY=your_key_here
```

---

## 4. Test the Skill

```powershell
# Load the script
. .agent/skills/code-to-video/scripts/Generate-CodeVideo.ps1

# Generate a test video
Generate-CodeVideo -File "demo.html" -Language "en" -Duration 30
```

---

## Troubleshooting

**Error: "Cannot find module 'playwright'"**
```powershell
Solution: Install Playwright locally
npm install playwright
```

**Error: "Executable doesn't exist"**
```powershell
Solution: Install Chromium browser
npx playwright install chromium
```

**Error: "Port 8080 already in use"**
```powershell
Solution: Stop other servers or use different port
Get-Process | Where-Object { $_.ProcessName -like "*python*" } | Stop-Process -Force
```

---

## What Gets Installed

```
your-project/
├── .agent/              ← Copied from template
├── node_modules/        ← Created by npm install
│   └── playwright/      ← ~200 MB
├── package.json         ← Created by npm init
└── package-lock.json    ← Created by npm install
```

**Add to .gitignore:**
```
node_modules/
package-lock.json
```

---

**Ready to create tutorial videos!** 🎉
