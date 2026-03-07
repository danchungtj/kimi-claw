# Scripts Directory

**Centralized location for all project automation scripts**

## 📁 IB Subject Generator Scripts

### Python Scripts

#### `download_bioninja_pdfs.py`
**Purpose:** Download PDF files from BioNinja website  
**Usage:**
```bash
python .agent/scripts/download_bioninja_pdfs.py
```
**Description:** Automatically downloads IB Biology topic PDFs from BioNinja for offline processing.

#### `extract_pdf_images.py`
**Purpose:** Extract images from PDF files  
**Usage:**
```bash
python .agent/scripts/extract_pdf_images.py
```
**Description:** Uses PyMuPDF to extract all images from PDFs in `topic-notes-pdfs/` folder and save them to `images/` organized by topic.

---

### PowerShell Scripts - Content Generation

#### `create-topics.ps1`
**Purpose:** Generate topic landing pages  
**Usage:**
```powershell
.\.agent\scripts\create-topics.ps1
```
**Description:** Creates subtopic landing pages (e.g., `topic-1-biomolecules.html`) with navigation cards.

---

### PowerShell Scripts - Batch Updates

#### `update-content-pages.ps1`
**Purpose:** Update back buttons and footers across all content pages  
**Usage:**
```powershell
cd IB-Biology-Syllabus
..\.agent\scripts\update-content-pages.ps1
```
**Description:** Updates:
- Back button links to point to subtopic landing pages
- Back button text to "← Back to Topic Overview"
- Adds standardized footer with TEHS logo

#### `update-stylesheets.ps1`
**Purpose:** Update stylesheet references in all HTML files  
**Usage:**
```powershell
.\.agent\scripts\update-stylesheets.ps1
```
**Description:** Ensures all HTML files link to `styles.css` correctly.

---

### PowerShell Scripts - Fixes & Maintenance

#### `final-fixes.ps1`
**Purpose:** Apply final styling fixes  
**Usage:**
```powershell
cd IB-Biology-Syllabus
..\.agent\scripts\final-fixes.ps1
```
**Description:** Updates back button opacity and footer spacing.

#### `fix-duplicates.ps1`
**Purpose:** Remove duplicate attribution sections  
**Usage:**
```powershell
cd IB-Biology-Syllabus
..\.agent\scripts\fix-duplicates.ps1
```
**Description:** Removes duplicate footer sections and updates back button text.

#### `fix-emoji-encoding.ps1`
**Purpose:** Fix emoji encoding issues  
**Usage:**
```powershell
cd IB-Biology-Syllabus
..\.agent\scripts\fix-emoji-encoding.ps1
```
**Description:** Fixes garbled emoji characters using proper UTF-8 BOM encoding.

#### `remove-emoji.ps1`
**Purpose:** Remove emojis from footers  
**Usage:**
```powershell
cd IB-Biology-Syllabus
..\.agent\scripts\remove-emoji.ps1
```
**Description:** Removes the 📚 emoji from footer "Source Material" text.

---

## 🛠️ Project Setup Scripts

#### `init-project.ps1`
**Purpose:** Initialize new project from current directory  
**Usage:**
```powershell
.\.agent\scripts\init-project.ps1
```

#### `setup-new-project.ps1`
**Purpose:** Create new project with full structure  
**Usage:**
```powershell
.\.agent\scripts\setup-new-project.ps1 -ProjectName "my-project"
```

#### `rename-to-kebab-case.ps1`
**Purpose:** Rename folders to kebab-case format  
**Usage:**
```powershell
.\.agent\scripts\rename-to-kebab-case.ps1
```

#### `audit-folder-rename.ps1`
**Purpose:** Audit and update hardcoded folder references  
**Usage:**
```powershell
.\.agent\scripts\audit-folder-rename.ps1
```

---

## 🔍 Verification Scripts

#### `verify_all.py`
**Purpose:** Run all verification checks  
**Usage:**
```bash
python .agent/scripts/verify_all.py
```

#### `checklist.py`
**Purpose:** Project audit checklist  
**Usage:**
```bash
python .agent/scripts/checklist.py .
```

---

## 🚀 Development Scripts

#### `auto_preview.py`
**Purpose:** Auto-refresh preview server  
**Usage:**
```bash
python .agent/scripts/auto_preview.py
```

#### `session_manager.py`
**Purpose:** Manage development sessions  
**Usage:**
```bash
python .agent/scripts/session_manager.py
```

---

## 📝 Usage Notes

### Running from Project Root
```powershell
# Python scripts
python .agent/scripts/extract_pdf_images.py

# PowerShell scripts
.\.agent\scripts\update-stylesheets.ps1
```

### Running from Subject Folder
```powershell
cd IB-Biology-Syllabus

# Python scripts
python ..\.agent\scripts\extract_pdf_images.py

# PowerShell scripts
..\.agent\scripts\update-content-pages.ps1
```

### Execution Policy (Windows)
If you get execution policy errors:
```powershell
powershell -ExecutionPolicy Bypass -File .agent/scripts/script-name.ps1
```

---

**Last Updated:** 2026-02-08  
**Total Scripts:** 17 (9 IB-specific, 8 project utilities)
