"""
Builds Alina's formatted CV as a Microsoft Word .docx document.
Mirrors the A4 two-column layout of alina-cv-2027.html:
  - Dark sidebar: Contact, Education, Academic Profile, Honors
  - White main:   Name header, Activities, Skills, Interests
Run:  python build_alina_cv.py
Output: alina-cv-2027.docx
"""

from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ── Brand colors ────────────────────────────────────────────
GOLD       = RGBColor(0xD4, 0xA8, 0x4B)
DARK_BG    = "1C2128"   # sidebar background (hex, no #)
LIGHT_TEXT = RGBColor(0xE6, 0xED, 0xF3)
MUTED      = RGBColor(0x8B, 0x94, 0x9E)
INK        = RGBColor(0x0D, 0x11, 0x17)
BODY_GRAY  = RGBColor(0x33, 0x33, 0x33)
SUBTLE     = RGBColor(0x66, 0x66, 0x66)


# ── Word XML helpers ────────────────────────────────────────
def shade_cell(cell, fill_hex):
    """Apply a background fill to a table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),  'clear')
    shd.set(qn('w:color'),'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)


def set_cell_margins(cell, top=4, right=8, bottom=4, left=8):
    """Set cell internal margins in points (1/8 of a point via twips: 1pt = 20twips... actually w:tcMar uses twips: 1 inch = 1440 twips)."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for side, val in (('top', top), ('right', right), ('bottom', bottom), ('left', left)):
        node = OxmlElement(f'w:{side}')
        # twips: 1 point = 20 twips
        node.set(qn('w:w'), str(val * 20))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)


def set_col_widths(table, widths_mm):
    """Force column widths (in mm) on every cell — Word needs this set per cell."""
    table.autofit = False
    table.allow_autofit = False
    for row in table.rows:
        for idx, w in enumerate(widths_mm):
            row.cells[idx].width = Mm(w)


def set_cell_width(cell, width_mm):
    cell.width = Mm(width_mm)


def add_bottom_border(paragraph, color="D4A84B", size_pt=1.5):
    """Add a bottom border to a paragraph (used as section-header underline)."""
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'),   'single')
    bottom.set(qn('w:sz'),    str(int(size_pt * 8)))   # eighths of a point
    bottom.set(qn('w:space'), '2')
    bottom.set(qn('w:color'), color)
    pBdr.append(bottom)
    pPr.append(pBdr)


def suppress_space(paragraph, before=0, after=0, line=None):
    """Tighten paragraph spacing — Word default adds 8pt after each paragraph."""
    pf = paragraph.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after  = Pt(after)
    if line is not None:
        pf.line_spacing = line


# ── Content helpers ─────────────────────────────────────────
# Font name constants — Windows-installed only
FONT_SERIF = 'Georgia'
FONT_SANS  = 'Arial'   # Helvetica is not on Windows; Arial is the substitute


def add_run(paragraph, text, *, size=9, bold=False, italic=False,
            color=None, font=FONT_SERIF):
    r = paragraph.add_run(text)

    # Force the font on all four rFonts attributes so Word can't silently
    # substitute (ascii alone is not enough on Windows).
    rPr = r._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.insert(0, rFonts)
    rFonts.set(qn('w:ascii'),    font)
    rFonts.set(qn('w:hAnsi'),    font)
    rFonts.set(qn('w:cs'),       font)
    rFonts.set(qn('w:eastAsia'), font)

    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    if color is not None:
        r.font.color.rgb = color
    return r


def side_header(cell, text):
    """Sidebar section header: small-caps gold text with gold underline."""
    p = cell.add_paragraph()
    suppress_space(p, before=4, after=2, line=1.15)
    add_run(p, text.upper(), size=8.5, bold=True, color=GOLD,
            font=FONT_SANS)
    add_bottom_border(p, color="D4A84B", size_pt=0.75)


def side_label_value(cell, label, value, sub=None):
    """Compact label/value block used in the sidebar."""
    p_lbl = cell.add_paragraph()
    suppress_space(p_lbl, before=2, after=0, line=1.0)
    add_run(p_lbl, label.upper(), size=7.5, color=MUTED, font=FONT_SANS)

    p_val = cell.add_paragraph()
    suppress_space(p_val, before=0, after=0, line=1.15)
    add_run(p_val, value, size=8.5, color=LIGHT_TEXT, font=FONT_SANS)
    if sub:
        add_run(p_val, '  ' + sub, size=7.5, color=MUTED, font=FONT_SANS)


def main_header(cell, text):
    """Main-column section header: bold black with gold underline."""
    p = cell.add_paragraph()
    suppress_space(p, before=6, after=3, line=1.15)
    add_run(p, text.upper(), size=10.5, bold=True, color=INK,
            font='Georgia')
    add_bottom_border(p, color="D4A84B", size_pt=1.0)


def activity(cell, title, role, date, body):
    """One activity: title + dates row, then body paragraph."""
    p_head = cell.add_paragraph()
    suppress_space(p_head, before=3, after=0, line=1.2)
    add_run(p_head, title, size=9.5, bold=True, color=INK, font='Georgia')
    if role:
        add_run(p_head, '  ' + role, size=9, italic=True, color=SUBTLE, font='Georgia')
    # Tab-align the date to the right
    add_run(p_head, '\t' + date, size=8, color=SUBTLE, font=FONT_SANS)

    # Set a right tab stop near the right edge of the main column
    pPr = p_head._p.get_or_add_pPr()
    tabs = OxmlElement('w:tabs')
    tab = OxmlElement('w:tab')
    tab.set(qn('w:val'),    'right')
    tab.set(qn('w:pos'),    '9000')   # ~142mm in twips (1mm ≈ 56.7 twips)
    tabs.append(tab)
    pPr.append(tabs)

    p_body = cell.add_paragraph()
    suppress_space(p_body, before=1, after=2, line=1.35)
    add_run(p_body, body, size=8.5, color=BODY_GRAY, font='Georgia')


# ── Build the document ──────────────────────────────────────
doc = Document()

# A4 page with minimal margins so the table bleeds to the edges
section = doc.sections[0]
section.page_height = Mm(297)
section.page_width  = Mm(210)
section.top_margin    = Mm(0)
section.bottom_margin = Mm(0)
section.left_margin   = Mm(0)
section.right_margin  = Mm(0)

# Default font — force Georgia on the Normal style too
style = doc.styles['Normal']
style.font.name = FONT_SERIF
style.font.size = Pt(9.5)
# Same trick: set all four rFonts so Word doesn't fall back
rPr_normal = style.element.get_or_add_rPr()
rFonts_normal = rPr_normal.find(qn('w:rFonts'))
if rFonts_normal is None:
    rFonts_normal = OxmlElement('w:rFonts')
    rPr_normal.insert(0, rFonts_normal)
rFonts_normal.set(qn('w:ascii'),    FONT_SERIF)
rFonts_normal.set(qn('w:hAnsi'),    FONT_SERIF)
rFonts_normal.set(qn('w:cs'),       FONT_SERIF)
rFonts_normal.set(qn('w:eastAsia'), FONT_SERIF)

# Two-column table: 68mm sidebar + 142mm main = 210mm (full A4 width)
SIDEBAR_W = 68
MAIN_W    = 142
table = doc.add_table(rows=1, cols=2)
table.autofit = False
table.allow_autofit = False

# Force total table width to A4
tblPr = table._tbl.tblPr
tblW = OxmlElement('w:tblW')
tblW.set(qn('w:w'),   str(int(210 * 56.7)))    # twips
tblW.set(qn('w:type'), 'dxa')
tblPr.append(tblW)

sidebar = table.cell(0, 0)
main    = table.cell(0, 1)
set_cell_width(sidebar, SIDEBAR_W)
set_cell_width(main,    MAIN_W)

shade_cell(sidebar, DARK_BG)
# Generous left/right padding inside both cells so text never sits against
# the column edge. Matches the HTML version's 10mm sidebar / 12mm main padding.
# 1mm ≈ 2.83pt, so 10mm ≈ 28pt, 12mm ≈ 34pt.
set_cell_margins(sidebar, top=28, right=24, bottom=28, left=28)
set_cell_margins(main,    top=28, right=28, bottom=28, left=34)
sidebar.vertical_alignment = WD_ALIGN_VERTICAL.TOP
main.vertical_alignment    = WD_ALIGN_VERTICAL.TOP

# Clear the default empty paragraph that python-docx puts in each cell
sidebar.paragraphs[0].text = ''
main.paragraphs[0].text    = ''


# ───── SIDEBAR CONTENT ─────

side_header(sidebar, 'Contact')
side_label_value(sidebar, 'Phone',     '+86 15620491120')
side_label_value(sidebar, 'Email',     '15620491120@163.com')
side_label_value(sidebar, 'Address',
                 '3-3-702 Xiang Xieli',
                 sub='Diantai Dao, Heping Qu · Tianjin 300070, China')
side_label_value(sidebar, 'Date of Birth', '20 November 2008')
side_label_value(sidebar, 'Nationality',   'Chinese (PRC)')
side_label_value(sidebar, 'Personal Code', 'mtf393  (001788-0002)')

side_header(sidebar, 'Education')

# Education block 1
p = sidebar.add_paragraph()
suppress_space(p, before=2, after=0, line=1.2)
add_run(p, 'Tianjin Experimental HS', size=8.5, bold=True, color=LIGHT_TEXT, font=FONT_SANS)
p = sidebar.add_paragraph()
suppress_space(p, before=0, after=0, line=1.15)
add_run(p, 'Sept 2024 – June 2027', size=7.5, color=MUTED, font=FONT_SANS)
p = sidebar.add_paragraph()
suppress_space(p, before=0, after=3, line=1.2)
add_run(p, 'IB World School, code 001788', size=7.5, color=MUTED, font=FONT_SANS)
add_run(p, '\nGrade 10 Pre-DP · Grades 11–12 IB DP', size=7.5, color=MUTED, font=FONT_SANS)

# Education block 2
p = sidebar.add_paragraph()
suppress_space(p, before=2, after=0, line=1.2)
add_run(p, 'Tianjin No. 11 Middle School', size=8.5, bold=True, color=LIGHT_TEXT, font=FONT_SANS)
p = sidebar.add_paragraph()
suppress_space(p, before=0, after=0, line=1.15)
add_run(p, 'Sept 2021 – June 2024', size=7.5, color=MUTED, font=FONT_SANS)
p = sidebar.add_paragraph()
suppress_space(p, before=0, after=3, line=1.2)
add_run(p, 'Grades 7–9 (初一–初三)', size=7.5, color=MUTED, font=FONT_SANS)

side_header(sidebar, 'Academic Profile')
side_label_value(sidebar, 'Predicted IB', '45 / 45', sub='(top 1% at TEHS)')
side_label_value(sidebar, 'HL Subjects',  'Math AA, Biology, Chemistry')
side_label_value(sidebar, 'IELTS',        '7.5 overall',
                 sub='L 8.0 · R 8.0 · W 7.0 · S 6.5')
side_label_value(sidebar, 'Target Field', 'Biological Sciences')

side_header(sidebar, 'Honors & Awards')

# Bullet list without List Bullet style (which inherits indent we don't want)
def honor_bullet(cell, text):
    p = cell.add_paragraph()
    suppress_space(p, before=1, after=2, line=1.3)
    add_run(p, '▸  ', size=8.5, color=GOLD, font=FONT_SANS)
    add_run(p, text, size=8.5, color=LIGHT_TEXT, font=FONT_SANS)

honor_bullet(sidebar, 'iGEM 2025 Global Gold Medal — Grand Jamboree, Paris (Nov 2025)')
honor_bullet(sidebar, 'Predicted IB Score 45 / 45 — top 1% of TEHS ID.IB cohort')


# ───── MAIN COLUMN CONTENT ─────

# Name header (oversized)
p_name = main.add_paragraph()
suppress_space(p_name, before=0, after=0, line=1.0)
add_run(p_name, 'LIU YUJIA', size=24, bold=True, color=INK, font='Georgia')

p_zh = main.add_paragraph()
suppress_space(p_zh, before=2, after=0, line=1.1)
add_run(p_zh, '刘雨佳  ·  Alina', size=11, color=SUBTLE, font='Georgia')

p_tag = main.add_paragraph()
suppress_space(p_tag, before=4, after=0, line=1.1)
add_run(p_tag, 'BIOLOGICAL SCIENCES  ·  2027 UNIVERSITY ENTRY',
        size=8.5, bold=True, color=GOLD, font=FONT_SANS)

p_contact = main.add_paragraph()
suppress_space(p_contact, before=6, after=0, line=1.3)
add_run(p_contact, '15620491120@163.com', size=8.5, color=SUBTLE, font=FONT_SANS)
add_run(p_contact, '  |  ', size=8.5, color=GOLD, bold=True, font=FONT_SANS)
add_run(p_contact, '+86 15620491120', size=8.5, color=SUBTLE, font=FONT_SANS)
add_run(p_contact, '  |  ', size=8.5, color=GOLD, bold=True, font=FONT_SANS)
add_run(p_contact, 'Tianjin, China', size=8.5, color=SUBTLE, font=FONT_SANS)

# Spacer
p_sp = main.add_paragraph()
suppress_space(p_sp, before=4, after=0, line=1.0)

# Activities
main_header(main, 'Extracurricular Activities')

activities = [
    ('iGEM Competition — Global Gold Medal', '',
     'Mar – Nov 2025',
     'Global Gold Medal, iGEM 2025 Grand Jamboree. Engineered Mn-SOD preventive eye drops '
     'for early-stage cataracts by combining Transformer deep-learning with wet-lab validation '
     'at Nanjing Tech University. Co-authored background research, ran Phase-I experiments, '
     'designed outreach content for the “Nanjing BioX” Xiaohongshu channel, and presented at '
     'the Grand Jamboree in Paris.'),

    ('School Field Trip — Xishuangbanna Rainforest Research', '',
     'May 2026',
     'Climbed 40 m into the rainforest canopy to study vertical stratification, and ran '
     'quantitative food-web research at the CAS Tropical Botanical Garden. Sharpened field '
     'observation skills and confirmed goal of studying systems biology.'),

    ('Winogradsky Column — Independent Mesocosm Experiment', '',
     'Jun – Jul 2026',
     'Designed and built a Winogradsky column from local riverbank sediment to model microbial '
     'community succession. Tracked colour gradients and layer formation weekly via photography, '
     'and investigated microbial competition under anaerobic and micro-aerobic micro-environments.'),

    ('Vernal Sonnet Musical Club', '— Vice President',
     'Oct 2024 – Jun 2026',
     'Co-taught sessions on musical-theatre fundamentals and classic excerpt analysis; led '
     'planning and promotion for recruitment and festival performances, and built strong club '
     'solidarity through rehearsals over two years.'),

    ('Plays: Xianheng Hotel & The Merchant of Venice',
     '— Group Leader, Scriptwriter, Lead Actress',
     'Jun – Nov 2025',
     'Co-wrote the original play Xianheng Hotel, condensing Lu Xun’s archetypal characters into '
     'a single setting. Coordinated across departments as cast group leader, and cross-dressed '
     'to play Shylock in The Merchant of Venice in English.'),

    ('Piano — Systematic Classical Training', '',
     '2014 – present',
     '~10 years of piano study. Reached advanced études including Czerny 740 and classical '
     'sonatas through daily practice that built concentration, endurance and attention to detail. '
     'A primary outlet for relaxation and emotional expression through classical music.'),

    ('Skateboarding', '',
     'Oct 2025 – present',
     'Mastered cruising, pumping and entry-level tricks like the Ollie by scheduling practice '
     'in fragmented after-class time so schoolwork never slipped. Improved balance and '
     'coordination, and learned to embrace setbacks through countless falls and retries.'),

    ('Public Speaking Course', '',
     'School course',
     'Completed a structured public speaking course at Tianjin Experimental High School, '
     'developing speech structure, vocal delivery, audience engagement, and impromptu speaking '
     '— skills applied directly in iGEM project defence, booth outreach, and LiveStage '
     'presentations.'),

    ('AI Engineering Class', '',
     'School course',
     'Built functional applications throughout a project-based AI Engineering course: an IELTS '
     'preparation helper app and interactive video games using Three.js. Fluent in AI-assisted '
     'coding, API integration, and modern web-graphics libraries. Technologies: Three.js, API '
     'calls, Matter.js, SVG motion graphics, Chart.js, and mathematical simulation in JavaScript.'),
]

for title, role, date, body in activities:
    activity(main, title, role, date, body)

# Skills section (two sub-columns via a nested table)
main_header(main, 'Skills')

skills = [
    ('Languages',
     'Chinese (native), English (IELTS 7.5)'),
    ('Laboratory',
     'Wet-lab molecular biology; Phase-I experiments (Nanjing Tech University); microbial '
     'culturing (Winogradsky column); field ecology methods'),
    ('Computing',
     'Transformer deep-learning model validation; mathematical modeling (0D/1D); AI-assisted '
     'coding; API integration'),
    ('Web & Graphics',
     'Three.js (3D video games); Chart.js; Matter.js (2D physics); SVG motion graphics; '
     'JavaScript mathematical simulation; IELTS helper app development'),
    ('Communication',
     'Public speaking (formal course); speech structure; impromptu speaking; iGEM project '
     'defence (Paris)'),
    ('Performing Arts',
     'Piano (10 yrs, Czerny 740 études); musical theatre performance & direction; '
     'scriptwriting; stage production coordination'),
    ('Science Outreach',
     'Xiaohongshu “Nanjing BioX” content design; bilingual science communication (EN / ZH)'),
]

# Two-column skills sub-table
skills_table = main.add_table(rows=0, cols=2)
skills_table.autofit = False
skills_table.allow_autofit = False

# Half-width columns inside the main column (~62mm each)
for i in range(0, len(skills), 2):
    row = skills_table.add_row()
    left_cell  = row.cells[0]
    right_cell = row.cells[1]
    set_cell_width(left_cell,  62)
    set_cell_width(right_cell, 62)
    set_cell_margins(left_cell,  top=2, right=4, bottom=2, left=0)
    set_cell_margins(right_cell, top=2, right=0, bottom=2, left=4)

    # Left
    left_cell.paragraphs[0].text = ''
    cat, body = skills[i]
    p = left_cell.add_paragraph()
    suppress_space(p, before=2, after=0, line=1.15)
    add_run(p, cat.upper(), size=8, bold=True, color=GOLD, font=FONT_SANS)
    p = left_cell.add_paragraph()
    suppress_space(p, before=0, after=2, line=1.3)
    add_run(p, body, size=8.5, color=BODY_GRAY, font='Georgia')

    # Right (if odd count, leave blank)
    if i + 1 < len(skills):
        cat, body = skills[i + 1]
        right_cell.paragraphs[0].text = ''
        p = right_cell.add_paragraph()
        suppress_space(p, before=2, after=0, line=1.15)
        add_run(p, cat.upper(), size=8, bold=True, color=GOLD, font=FONT_SANS)
        p = right_cell.add_paragraph()
        suppress_space(p, before=0, after=2, line=1.3)
        add_run(p, body, size=8.5, color=BODY_GRAY, font='Georgia')

# Interests
main_header(main, 'Interests')
p = main.add_paragraph()
suppress_space(p, before=2, after=0, line=1.4)
add_run(p,
        'Systems biology, molecular biology, ecology, classical music, musical theatre, '
        'scriptwriting, skateboarding, AI engineering, generative web graphics.',
        size=8.5, color=BODY_GRAY, font='Georgia')


# ── Save ────────────────────────────────────────────────────
out_path = r'g:\AI CODING\= DAN PROJECTS\kimi-claw\research\admissions\students\alina-assets\alina-cv-2027.docx'
doc.save(out_path)
print(f'Saved: {out_path}')
