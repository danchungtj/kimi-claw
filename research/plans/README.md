# PDF Research Extraction Pipeline

A modular toolkit for extracting text, tables, figures, and images from academic PDFs.

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Process a Single PDF

```bash
python scripts/pdf_extractor.py path/to/paper.pdf
```

### 3. Batch Process a Folder

```bash
python scripts/pdf_extractor.py path/to/pdfs/
```

## Output Structure

Each processed PDF gets its own folder:

```
papers/
├── Paper-Title-2024/
│   ├── full_text.md       # All text content
│   ├── table_1.csv       # Extracted tables
│   ├── table_2.csv
│   ├── page1_img1.png    # Extracted images
│   ├── page2_fig1.png
│   └── metadata.json      # Title, author, pages
```

## Tool Comparison

| Feature | PyMuPDF | Camelot | Tabula | MinerU |
|---------|---------|---------|--------|--------|
| Text | ✅ Fast | ❌ | ❌ | ✅ |
| Tables (simple) | ⚠️ | ⚠️ | ✅ Best | ✅ |
| Tables (complex) | ❌ | ✅ Best | ⚠️ | ✅ |
| Images | ✅ | ❌ | ❌ | ✅ |
| OCR | ❌ | ❌ | ❌ | ✅ |
| GPU Required | ❌ | ❌ | ❌ | Recommended |

## Advanced Usage

### PyMuPDF: Full Page to Image

```python
import fitz
doc = fitz.open("paper.pdf")
page = doc[0]
pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))  # 2x zoom
pix.save("page1.png")
```

### Tabula: Extract Specific Pages

```python
import tabula
dfs = tabula.read_pdf("paper.pdf", pages=[2, 5, 10])
```

## TODO

- [ ] Add Camelot integration for complex tables
- [ ] Add MinerU for AI-powered extraction
- [ ] Add OCR support for scanned documents
- [ ] Add citation/reference extraction
- [ ] Add graph/chart detection
- [ ] Generate paper summaries with AI
