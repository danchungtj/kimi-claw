---
name: IB Subject HTML Generator
description: Complete workflow for generating interactive IB subject HTML resources from PDFs. Covers Biology, Physics, Mathematics, Chemistry, and Economics with image extraction, AI-powered content generation, and standardized navigation structure.
---

# IB Subject HTML Generator

**Purpose:** Generate complete, interactive HTML learning resources for IB Diploma subjects (Biology, Physics, Mathematics, Chemistry, Economics) from PDF source materials with automated image extraction, AI-powered content generation, and standardized navigation.

**Use this skill when:**
- Starting a new IB subject (Physics, Mathematics, Chemistry, Economics)
- Maintaining existing IB Biology content
- Updating navigation structures across topics
- Batch updating styling or footers
- Extracting and organizing images from PDFs

---

## 📁 Project Structure

```
ib-subject-html-maker/
├── .env                          # API keys (NEVER commit to Git)
├── .gitignore                    # Excludes .env, node_modules, etc.
├── IB-Biology-Syllabus/          # Subject folder (template for others)
│   ├── index.html                # Main landing page
│   ├── styles.css                # Unified stylesheet
│   ├── logos/                    # TEHS branding assets
│   │   └── TEHS LOGO TRANSPARENT.png
│   ├── images/                   # Extracted PDF images organized by topic
│   │   ├── biomolecules/
│   │   ├── cells/
│   │   ├── metabolism/
│   │   └── ...
│   ├── topic-notes-pdfs/         # Source PDF files from BioNinja
│   │   ├── 1.1-water.pdf
│   │   ├── 1.2-organic-compounds.pdf
│   │   └── ...
│   ├── topic-1-biomolecules.html # Subtopic landing page
│   ├── topic-2-cells.html
│   ├── ...
│   ├── 1-1-water.html            # Individual content page
│   ├── 1-2-organic-compounds.html
│   └── ...
├── PROMPT_BIOLOGY.md             # Subject-specific AI prompt
├── PROMPT_PHYSICS.md
├── PROMPT_MATHEMATICS.md
├── extract_pdf_images.py         # Image extraction script
└── download_bioninja_pdfs.py     # PDF downloader
```

---

## 🎯 Complete Workflow

### Phase 1: Setup & PDF Acquisition

#### 1.1 Create Subject Folder
```powershell
# For a new subject (e.g., Physics)
New-Item -ItemType Directory -Path "IB-Physics-Syllabus"
cd IB-Physics-Syllabus

# Create subdirectories
New-Item -ItemType Directory -Path "images", "logos", "topic-notes-pdfs"
```

#### 1.2 Download Source PDFs
**Option A: Manual Download**
- Visit source website (e.g., BioNinja: https://ib.bioninja.com.au/topic-notes/)
- Download PDFs for each topic/subtopic
- Save to `topic-notes-pdfs/` folder

**Option B: Automated Download (Python)**
```python
# Use download_bioninja_pdfs.py
python download_bioninja_pdfs.py
```

#### 1.3 Copy Assets
```powershell
# Copy TEHS logo
Copy-Item "..\IB-Biology-Syllabus\logos\TEHS LOGO TRANSPARENT.png" "logos\"

# Copy base styles.css
Copy-Item "..\IB-Biology-Syllabus\styles.css" "."
```

---

### Phase 2: Image Extraction

#### 2.1 Extract Images from PDFs
```python
# Run the extraction script
python extract_pdf_images.py

# Script will:
# 1. Scan all PDFs in topic-notes-pdfs/
# 2. Extract images using PyMuPDF (fitz)
# 3. Save to images/ folder organized by topic
# 4. Generate image inventory report
```

**Image Extraction Script (`extract_pdf_images.py`):**
```python
import fitz  # PyMuPDF
import os
from pathlib import Path

def extract_images_from_pdf(pdf_path, output_dir):
    """Extract all images from a PDF file"""
    doc = fitz.open(pdf_path)
    pdf_name = Path(pdf_path).stem
    
    # Create topic-specific folder
    topic_folder = output_dir / pdf_name
    topic_folder.mkdir(parents=True, exist_ok=True)
    
    image_count = 0
    for page_num in range(len(doc)):
        page = doc[page_num]
        image_list = page.get_images()
        
        for img_index, img in enumerate(image_list):
            xref = img[0]
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]
            image_ext = base_image["ext"]
            
            # Save image
            image_filename = f"{pdf_name}-page{page_num+1}-img{img_index+1}.{image_ext}"
            image_path = topic_folder / image_filename
            
            with open(image_path, "wb") as img_file:
                img_file.write(image_bytes)
            
            image_count += 1
    
    return image_count

# Main execution
pdf_dir = Path("topic-notes-pdfs")
output_dir = Path("images")

for pdf_file in pdf_dir.glob("*.pdf"):
    count = extract_images_from_pdf(pdf_file, output_dir)
    print(f"Extracted {count} images from {pdf_file.name}")
```

#### 2.2 Organize Images by Topic
```
images/
├── biomolecules/
│   ├── 1.1-water-diagram.jpeg
│   ├── 1.2-carbon-compounds.png
│   └── ...
├── cells/
│   ├── 2.1-cell-theory-timeline.png
│   ├── 2.2-prokaryote-vs-eukaryote.jpeg
│   └── ...
└── ...
```

---

### Phase 3: AI-Powered Content Generation

#### 3.1 Configure API Keys (.env file)

**CRITICAL: Never commit `.env` to Git!**

Create `.env` file in project root:
```bash
# Silicon Flow API (Primary - Image Generation)
SILICON_FLOW_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# DeepSeek API (Advanced Reasoning)
DEEPSEEK_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Z.ai / Zhipu AI (Vision/OCR for Chinese+English)
ZAI_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Pexels API (Stock Photos)
PEXELS_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Cloudflare (Deployment)
CF_ACCOUNT_ID=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
CF_API_TOKEN=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

**API Key Sources:**
- **Silicon Flow**: https://siliconflow.cn (20M tokens/month + 500 images/month FREE)
- **DeepSeek**: https://platform.deepseek.com ($5 free credit)
- **Z.ai**: https://open.bigmodel.cn (10M tokens/month FREE)
- **Pexels**: https://www.pexels.com/api/ (200 requests/hour FREE)
- **Cloudflare**: https://dash.cloudflare.com (Free tier available)

#### 3.2 Use Subject-Specific Prompts

Each subject has a specialized prompt file:
- `PROMPT_BIOLOGY.md`
- `PROMPT_PHYSICS.md`
- `PROMPT_MATHEMATICS.md`
- `PROMPT_CHEMISTRY.md`
- `PROMPT_ECONOMICS.md`

**Example Usage:**
```
@PROMPT_BIOLOGY.md

Generate content for Topic 1.1: Water
- Include hydrogen bonding diagram
- Explain thermal properties
- Add IB exam-style questions
```

#### 3.3 Generate Images with AI

**Using Silicon Flow API:**
```python
import os
import requests
from dotenv import load_dotenv

load_dotenv()

def generate_diagram(prompt, output_path):
    """Generate educational diagram using FLUX.1"""
    api_key = os.getenv('SILICON_FLOW_API_KEY')
    
    response = requests.post(
        'https://api.siliconflow.cn/v1/images/generations',
        headers={'Authorization': f'Bearer {api_key}'},
        json={
            'model': 'black-forest-labs/FLUX.1-schnell',
            'prompt': f"Educational diagram: {prompt}. Clean, labeled, scientific illustration style.",
            'image_size': '1024x1024',
            'num_inference_steps': 20
        }
    )
    
    if response.status_code == 200:
        image_url = response.json()['images'][0]['url']
        # Download and save image
        img_data = requests.get(image_url).content
        with open(output_path, 'wb') as f:
            f.write(img_data)
        return True
    return False

# Example: Generate cell membrane diagram
generate_diagram(
    "Fluid mosaic model of cell membrane with phospholipid bilayer, proteins, cholesterol",
    "images/cells/2.4-membrane-structure-diagram.png"
)
```

---

### Phase 4: HTML Structure Creation

#### 4.1 Navigation Hierarchy

**3-Level Structure:**
1. **Main Index** (`index.html`) - All topics overview
2. **Subtopic Landing Pages** (`topic-1-biomolecules.html`) - Subtopic cards
3. **Content Pages** (`1-1-water.html`) - Detailed content

#### 4.2 Create Main Index

**File:** `index.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>IB Biology Syllabus</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <header class="header">
        <h1>🧬 IB Biology Syllabus</h1>
        <p>Interactive Learning Resources</p>
    </header>
    
    <div class="container">
        <main class="main-content">
            <h2 class="section-title">📘 Standard Level Topics</h2>
            <div class="topics-grid">
                <!-- Topic Card Template -->
                <div class="topic-card active" onclick="window.location.href='topic-1-biomolecules.html'">
                    <div class="topic-number">01</div>
                    <h3 class="topic-title">Biomolecules</h3>
                    <p class="topic-description">Water, carbohydrates, lipids, proteins, nucleic acids.</p>
                    <span class="badge available">✓ Available Now</span>
                </div>
                <!-- Repeat for all SL topics -->
            </div>
            
            <h2 class="section-title">🎓 Higher Level Topics</h2>
            <div class="topics-grid">
                <!-- HL topic cards -->
            </div>
        </main>
    </div>
</body>
</html>
```

#### 4.3 Create Subtopic Landing Pages

**File:** `topic-1-biomolecules.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Topic 1: Biomolecules - IB Biology</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <a href="index.html" class="back-button">← Back to Syllabus</a>
    
    <header class="header">
        <h1>🧪 Topic 1: Biomolecules</h1>
        <p>The chemistry of life</p>
        <span class="topic-badge">IB Biology SL Topic</span>
    </header>
    
    <div class="container">
        <main class="subtopics-grid">
            <!-- Subtopic Card Template -->
            <a href="1-1-water.html" class="subtopic-card">
                <div class="subtopic-number">1.1</div>
                <div class="subtopic-icon">💧</div>
                <h3 class="subtopic-title">Water</h3>
                <p class="subtopic-description">Hydrogen bonding and properties</p>
                <ul class="subtopic-topics">
                    <li>Hydrogen bonding</li>
                    <li>Thermal properties</li>
                    <li>Cohesion & adhesion</li>
                    <li>Solvent properties</li>
                </ul>
            </a>
            <!-- Repeat for all subtopics -->
        </main>
    </div>
</body>
</html>
```

#### 4.4 Create Content Pages

**File:** `1-1-water.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Topic 1.1: Water | IB Biology</title>
    <link rel="stylesheet" href="styles.css">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
    <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
    <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"></script>
</head>
<body>
    <a href="topic-1-biomolecules.html" class="back-button">← Back to Topic Overview</a>
    
    <header class="header">
        <h1>💧 IB Biology Topic 1.1</h1>
        <p>Water</p>
    </header>
    
    <div class="container">
        <nav class="sidebar">
            <h3>📖 Contents</h3>
            <ul class="nav-list">
                <li><a href="#intro">Introduction</a></li>
                <li><a href="#structure">Molecular Structure</a></li>
                <li><a href="#properties">Properties</a></li>
                <li><a href="#exam-questions">IB-Style Questions</a></li>
            </ul>
        </nav>
        
        <main class="main-content">
            <section id="intro" class="section">
                <h2>💧 Introduction to Water</h2>
                <p>Water is essential for life...</p>
                
                <img src="images/biomolecules/1.1-water-structure.jpeg" 
                     alt="Water molecule showing hydrogen bonding" 
                     class="content-image">
            </section>
            
            <!-- More sections -->
            
            <section id="exam-questions" class="section">
                <h2>📝 IB Exam-Style Questions</h2>
                <details>
                    <summary><strong>Question 1:</strong> Explain hydrogen bonding in water. <strong>[3 marks]</strong></summary>
                    <div>
                        <h4>Mark Scheme:</h4>
                        <ul>
                            <li>Oxygen is more electronegative than hydrogen [1 mark]</li>
                            <li>Creates partial charges (δ+ and δ-) [1 mark]</li>
                            <li>Hydrogen of one molecule attracted to oxygen of another [1 mark]</li>
                        </ul>
                    </div>
                </details>
            </section>
            
            <!-- Footer -->
            <div class="attribution">
                <p><strong>Source Material</strong></p>
                <p>Content adapted from IB Biology syllabus materials</p>
                <p>Edited and checked by TEHS IB Biology Department, Kimi K2.5 and Claude Opus 4.5</p>
                <p>Images from <a href="https://ib.bioninja.com.au/topic-notes/" target="_blank">BioNinja</a></p>
                <p>Additional resources: <a href="https://www.biologyforlife.com/syllabus.html" target="_blank">Biology For Life</a></p>
                <div style="margin-top: 1rem;">
                    <img src="logos/TEHS LOGO TRANSPARENT.png" alt="TEHS Logo" style="height: 60px; opacity: 0.8;">
                </div>
            </div>
        </main>
    </div>
    
    <script>
        // KaTeX rendering for math equations
        document.addEventListener("DOMContentLoaded", function() {
            renderMathInElement(document.body, {
                delimiters: [
                    {left: "$$", right: "$$", display: true},
                    {left: "$", right: "$", display: false}
                ]
            });
        });
        
        // Smooth scrolling navigation
        document.querySelectorAll('.nav-list a').forEach(anchor => {
            anchor.addEventListener('click', function(e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                target.scrollIntoView({behavior: 'smooth', block: 'start'});
            });
        });
    </script>
</body>
</html>
```

---

### Phase 5: Styling & Design System

#### 5.1 Unified Stylesheet (styles.css)

**Design Theme: Dark Night / Golden Amber**

**Color Palette:**
- Primary Dark Blue: `#1e3a5f`
- Secondary Blue: `#2c5282`
- Golden Amber: `#c9a227`
- Light Background: `#f5f7fa`
- Gradient Background: `linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%)`

**Key Components:**
```css
/* Back Button - Dark Blue, Top Right */
.back-button {
    position: fixed;
    top: 2rem;
    right: 2rem;
    background: rgba(30, 58, 95, 0.85);
    color: white;
    padding: 0.8rem 1.5rem;
    border-radius: 8px;
    text-decoration: none;
    font-weight: 600;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.2);
    transition: all 0.3s ease;
    z-index: 1000;
}

.back-button:hover {
    background: rgba(30, 58, 95, 1);
    transform: translateY(-2px);
    box-shadow: 0 6px 12px rgba(0, 0, 0, 0.3);
}

/* Attribution Footer - Single Spaced */
.attribution {
    background: #f0f4f8;
    border-top: 3px solid #c9a227;
    padding: 1.5rem;
    margin-top: 3rem;
    border-radius: 6px;
    text-align: center;
    line-height: 1.0;
}
```

**Full stylesheet available in:** `.agent/skills/ib-subject-generator/assets/styles.css`

#### 5.2 Design Principles

**🚫 BANNED ELEMENTS:**
- ❌ Purple/violet colors (use blue/amber only)
- ❌ Standard template layouts
- ❌ Generic stock photos without context

**✅ REQUIRED ELEMENTS:**
- ✅ Consistent navigation hierarchy
- ✅ TEHS logo in footer (60px height, 0.8 opacity)
- ✅ Dark blue back button (top-right, 85% opacity)
- ✅ Golden amber accents for highlights
- ✅ Responsive design (mobile-friendly)
- ✅ KaTeX for mathematical equations
- ✅ Smooth scrolling navigation

---

### Phase 6: Batch Updates & Maintenance

#### 6.1 Update All Back Buttons

**PowerShell Script:**
```powershell
# update-back-buttons.ps1
$contentPages = Get-ChildItem -Path "." -Filter "*.html" | Where-Object { 
    $_.Name -match '^\d+-\d+-.+\.html$' 
}

foreach ($file in $contentPages) {
    $content = Get-Content -Path $file.FullName -Raw -Encoding UTF8
    
    # Determine topic number
    if ($file.Name -match '^(\d+)-') {
        $topicNum = $matches[1]
        
        # Map to landing page
        $landingPageMap = @{
            '1' = 'topic-1-biomolecules.html'
            '2' = 'topic-2-cells.html'
            # ... add all topics
        }
        
        $landingPage = $landingPageMap[$topicNum]
        
        # Update back button link
        $content = $content -replace 'href="index\.html" class="back-button"', "href=`"$landingPage`" class=`"back-button`""
        
        Set-Content -Path $file.FullName -Value $content -Encoding UTF8 -NoNewline
    }
}
```

#### 6.2 Update All Footers

**PowerShell Script:**
```powershell
# update-footers.ps1
$newFooter = @'
<div class="attribution">
    <p><strong>Source Material</strong></p>
    <p>Content adapted from IB Biology syllabus materials</p>
    <p>Edited and checked by TEHS IB Biology Department, Kimi K2.5 and Claude Opus 4.5</p>
    <p>Images from <a href="https://ib.bioninja.com.au/topic-notes/" target="_blank">BioNinja</a></p>
    <p>Additional resources: <a href="https://www.biologyforlife.com/syllabus.html" target="_blank">Biology For Life</a></p>
    <div style="margin-top: 1rem;">
        <img src="logos/TEHS LOGO TRANSPARENT.png" alt="TEHS Logo" style="height: 60px; opacity: 0.8;">
    </div>
</div>
'@

$contentPages = Get-ChildItem -Path "." -Filter "*.html" | Where-Object { 
    $_.Name -match '^\d+-\d+-.+\.html$' 
}

foreach ($file in $contentPages) {
    $content = Get-Content -Path $file.FullName -Raw -Encoding UTF8
    
    # Replace or add footer
    if ($content -match '<div class="attribution">.*?</div>\s*</main>') {
        $content = $content -replace '<div class="attribution">.*?</div>(\s*</main>)', "$newFooter`$1"
    } elseif ($content -match '</main>') {
        $content = $content -replace '(\s*</main>)', "`n$newFooter`n`$1"
    }
    
    Set-Content -Path $file.FullName -Value $content -Encoding UTF8 -NoNewline
}
```

#### 6.3 Update Styles Globally

**PowerShell Script:**
```powershell
# update-stylesheets.ps1
# Updates styles.css reference in all HTML files

$allHtmlFiles = Get-ChildItem -Path "." -Filter "*.html" -Recurse

foreach ($file in $allHtmlFiles) {
    $content = Get-Content -Path $file.FullName -Raw -Encoding UTF8
    
    # Ensure styles.css is linked
    if ($content -notmatch '<link rel="stylesheet" href="styles.css">') {
        $content = $content -replace '</head>', '    <link rel="stylesheet" href="styles.css">`n</head>'
        Set-Content -Path $file.FullName -Value $content -Encoding UTF8 -NoNewline
    }
}
```

---

## 🔧 Troubleshooting

### Issue: Images Not Displaying
**Solution:**
```html
<!-- Use relative paths from content page location -->
<img src="images/biomolecules/1.1-water.jpeg" class="content-image">

<!-- NOT absolute paths -->
<img src="/images/biomolecules/1.1-water.jpeg">
```

### Issue: Back Button Not Visible
**Solution:** Check `styles.css` has correct styling:
```css
.back-button {
    background: rgba(30, 58, 95, 0.85); /* NOT white! */
    z-index: 1000; /* Ensure it's on top */
}
```

### Issue: Math Equations Not Rendering
**Solution:** Ensure KaTeX is loaded:
```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"></script>
```

### Issue: Browser Caching Old Styles
**Solution:** Hard refresh:
- Windows: `Ctrl + F5`
- Mac: `Cmd + Shift + R`

---

## 📋 Checklist for New Subject

- [ ] Create subject folder (`IB-Physics-Syllabus/`)
- [ ] Create subdirectories (`images/`, `logos/`, `topic-notes-pdfs/`)
- [ ] Download source PDFs
- [ ] Extract images using `extract_pdf_images.py`
- [ ] Copy `styles.css` and TEHS logo
- [ ] Configure `.env` with API keys
- [ ] Create `index.html` with all topics
- [ ] Create subtopic landing pages
- [ ] Generate content pages with AI assistance
- [ ] Test all navigation links
- [ ] Verify image paths
- [ ] Test on mobile devices
- [ ] Deploy to Cloudflare Pages (optional)

---

## 🚀 Deployment (Optional)

### Cloudflare Pages Deployment

```bash
# Install Wrangler CLI
npm install -g wrangler

# Login to Cloudflare
wrangler login

# Deploy
wrangler pages deploy IB-Biology-Syllabus --project-name ib-biology
```

**Custom Domain:** `ib-biology.tehsib.org`

---

## 📚 Related Skills

- **`powershell-windows`** - PowerShell scripting patterns
- **`frontend-design`** - UI/UX design principles
- **`institutional-ui-design-standards`** - TEHS branding guidelines

---

## 🎓 Subject-Specific Notes

### Biology
- Source: BioNinja (https://ib.bioninja.com.au)
- 12 topics (8 SL, 4 HL)
- Heavy use of diagrams and processes

### Physics
- Source: Physics & Maths Tutor
- Mathematical equations (use KaTeX)
- Diagrams for circuits, forces, waves

### Mathematics
- Source: IB Mathematics resources
- Heavy LaTeX/KaTeX usage
- Interactive graphs (consider Chart.js)

### Chemistry
- Source: ChemGuide, RSC
- Molecular structures (consider 3Dmol.js)
- Reaction mechanisms

### Economics
- Source: Economics Online
- Graphs and charts (use Chart.js)
- Case studies and real-world examples

---

**Last Updated:** 2026-02-08
**Version:** 1.0
**Maintainer:** TEHS IB Biology Department
