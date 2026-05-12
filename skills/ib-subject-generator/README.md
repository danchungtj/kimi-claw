# IB Subject HTML Generator

**Quick Start Skill for generating complete IB subject HTML resources**

## 📁 Skill Contents

```
ib-subject-generator/
├── SKILL.md                           # Complete workflow documentation
├── assets/
│   ├── styles.css                     # Unified stylesheet (Dark Blue/Golden Amber theme)
│   ├── style-guide.md                 # Design system & component guidelines
│   ├── template-main-index.html       # Template for subject index page
│   ├── template-subtopic-landing.html # Template for topic landing pages
│   └── template-content-page.html     # Template for individual content pages
└── README.md                          # This file
```

## 🚀 Quick Start

### For a New Subject (e.g., Physics):

1. **Create folder structure:**
   ```powershell
   New-Item -ItemType Directory -Path "IB-Physics-Syllabus"
   cd IB-Physics-Syllabus
   New-Item -ItemType Directory -Path "images", "logos", "topic-notes-pdfs"
   ```

2. **Copy templates:**
   ```powershell
   Copy-Item ".agent\skills\ib-subject-generator\assets\styles.css" "."
   Copy-Item ".agent\skills\ib-subject-generator\assets\template-main-index.html" "index.html"
   ```

3. **Download PDFs** to `topic-notes-pdfs/`

4. **Extract images:**
   ```python
   python extract_pdf_images.py
   ```

5. **Generate content** using subject-specific prompt:
   ```
   @PROMPT_PHYSICS.md
   Generate content for Topic 1.1: Kinematics
   ```

## 📖 Full Documentation

See **[SKILL.md](SKILL.md)** for:
- Complete workflow (6 phases)
- API configuration (.env setup)
- Image generation with Silicon Flow
- Batch update PowerShell scripts
- Troubleshooting guide
- Deployment instructions

## 🎨 Design System

See **[assets/style-guide.md](assets/style-guide.md)** for:
- Color palette (Dark Blue #1e3a5f + Golden Amber #c9a227)
- Typography system
- Component styles
- Layout patterns
- Content guidelines

## 🔑 Required API Keys

Configure in `.env` file:
- **Silicon Flow** (Image generation) - https://siliconflow.cn
- **DeepSeek** (Advanced reasoning) - https://platform.deepseek.com
- **Z.ai** (Vision/OCR) - https://open.bigmodel.cn
- **Pexels** (Stock photos) - https://www.pexels.com/api/

## ✅ Checklist for New Subject

- [ ] Create subject folder
- [ ] Copy templates and assets
- [ ] Download source PDFs
- [ ] Extract images
- [ ] Configure .env with API keys
- [ ] Generate content pages
- [ ] Test navigation
- [ ] Verify responsive design

## 🎯 Subjects Supported

- ✅ Biology (Complete - 12 topics, 57 pages)
- ⏳ Physics (Template ready)
- ⏳ Mathematics (Template ready)
- ⏳ Chemistry (Template ready)
- ⏳ Economics (Template ready)

---

**Version:** 1.0  
**Last Updated:** 2026-02-08  
**Maintainer:** TEHS IB Biology Department
