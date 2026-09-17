#!/usr/bin/env python3
"""
Add bilingual (EN/ZH) glossary toggles to all IB Physics experiment pages
Extracts English glossary terms, generates Chinese translations, and updates HTML
"""

import os
import re
import json
from pathlib import Path
from typing import List, Dict, Tuple

# Glossary translations database
TRANSLATIONS = {
    # Energy terms (rollercoaster)
    "Kinetic Energy (KE)": "动能（KE）",
    "Gravitational Potential Energy (GPE)": "重力势能（GPE）",
    "Thermal Energy": "热能",
    "Mechanical Energy": "机械能",
    "Conservation of Energy": "能量守恒",
    "Work-Energy Theorem": "功能定理",
    "Friction": "摩擦力",
    "Energy Transformation": "能量转化",
    
    # Nuclear/Radioactivity terms (half-life)
    "Activity (A)": "活度（A）",
    "Decay Constant (λ)": "衰变常数（λ）",
    "Decay Probability": "衰变概率",
    "Exponential Decay": "指数衰变",
    "Half-Life (t½)": "半衰期（t½）",
    "Measured vs Theoretical Half-Life": "实测半衰期与理论半衰期",
    "N₀ (Initial Nuclei)": "N₀（初始核数）",
    "Nuclear Decay": "核衰变",
    "Radioactive Decay": "放射性衰变",
    
    # Add more translations as needed...
}

def extract_glossary_section(html_content: str) -> Tuple[int, int, str]:
    """
    Extract glossary section from HTML
    Returns: (start_pos, end_pos, glossary_html)
    """
    # Find glossary panel
    pattern = r'(<!--\s*Glossary Panel\s*-->.*?</div>\s*</details>\s*</div>)'
    match = re.search(pattern, html_content, re.DOTALL)
    
    if not match:
        return None, None, None
    
    return match.start(), match.end(), match.group(1)


def extract_terms(glossary_html: str) -> List[Dict[str, str]]:
    """
    Extract glossary terms from HTML
    Returns list of {title, definition}
    """
    terms = []
    
    # Pattern to match term blocks
    term_pattern = r'<div style="padding:0\.5rem 0;[^"]*">\s*<strong[^>]*>([^<]+)</strong>\s*<div[^>]*>([^<]+(?:<[^>]+>[^<]*</[^>]+>)*[^<]*)</div>\s*</div>'
    
    matches = re.finditer(term_pattern, glossary_html, re.DOTALL)
    
    for match in matches:
        title = match.group(1).strip()
        definition = match.group(2).strip()
        # Clean up definition
        definition = re.sub(r'\s+', ' ', definition)
        terms.append({"title": title, "definition": definition})
    
    return terms


def generate_bilingual_glossary(terms: List[Dict[str, str]]) -> str:
    """
    Generate bilingual glossary HTML with EN/ZH toggle
    """
    # Header with toggle
    html = '''            <!-- Glossary Panel -->
            <div class="insight-panel" style="margin-top: 1rem;">
                <details open>
                    <summary
                        style="cursor:pointer; list-style:none; display:flex; align-items:center; justify-content:space-between; border:none; padding:0; margin:0; background:transparent;">
                        <h3 style="margin:0;">📖 Glossary</h3>
                        <div style="display:flex; align-items:center; gap:1rem;">
                            <div class="lang-toggle">
                                <button class="lang-btn active" data-lang="en" onclick="toggleLanguage('en')">EN</button>
                                <button class="lang-btn" data-lang="zh" onclick="toggleLanguage('zh')">ZH</button>
                            </div>
                            <span style="font-size:0.8rem; color:#888; font-weight:400;">click to collapse</span>
                        </div>
                    </summary>
                    <div style="margin-top: 0.75rem; display:grid; gap:0.6rem;">
'''
    
    # Add each term
    for i, term in enumerate(terms):
        title_en = term['title']
        def_en = term['definition']
        
        # Get Chinese translation (use placeholder if not found)
        title_zh = TRANSLATIONS.get(title_en, f"【{title_en}】")
        def_zh = f"【待翻译】{def_en}"  # Placeholder for now
        
        html += f'''                        <!-- Term {i+1}: {title_en} -->
                        <div class="glossary-term">
                            <div class="term-en">
                                <strong style="color:#1e3a5f;">{title_en}</strong>
                                <div style="color:#555; font-size:0.88rem; margin-top:2px;">{def_en}</div>
                            </div>
                            <div class="term-zh hidden">
                                <strong style="color:#1e3a5f;">{title_zh}</strong>
                                <div style="color:#555; font-size:0.88rem; margin-top:2px;">{def_zh}</div>
                            </div>
                        </div>
                        
'''
    
    # Footer with CSS and JavaScript
    html += '''                    </div>
                </details>
            </div>
            
            <style>
            .lang-toggle {
                display: flex;
                gap: 0.25rem;
                font-size: 0.85rem;
                background: #f8f9fa;
                padding: 0.25rem 0.4rem;
                border-radius: 6px;
            }

            .lang-btn {
                padding: 0.25rem 0.5rem;
                border: none;
                background: transparent;
                cursor: pointer;
                color: #64748b;
                font-weight: 500;
                transition: all 0.2s;
                border-radius: 4px;
            }

            .lang-btn.active {
                background: #3b82f6;
                color: white;
            }

            .lang-btn:hover:not(.active) {
                background: #e2e8f0;
            }

            .glossary-term .term-en,
            .glossary-term .term-zh {
                padding: 0.5rem 0;
                border-bottom: 1px solid #f0f0f0;
            }

            .glossary-term:last-child .term-en,
            .glossary-term:last-child .term-zh {
                border-bottom: none;
            }

            .hidden {
                display: none !important;
            }
            </style>
            
            <script>
            // Initialize language preference from localStorage
            let currentLang = localStorage.getItem('glossaryLang') || 'en';

            function toggleLanguage(lang) {
                currentLang = lang;
                localStorage.setItem('glossaryLang', lang);
                
                // Update all glossary terms
                document.querySelectorAll('.glossary-term').forEach(term => {
                    const enDiv = term.querySelector('.term-en');
                    const zhDiv = term.querySelector('.term-zh');
                    
                    if (lang === 'en') {
                        enDiv.classList.remove('hidden');
                        zhDiv.classList.add('hidden');
                    } else {
                        enDiv.classList.add('hidden');
                        zhDiv.classList.remove('hidden');
                    }
                });
                
                // Update toggle buttons
                document.querySelectorAll('.lang-btn').forEach(btn => {
                    btn.classList.toggle('active', btn.dataset.lang === lang);
                });
            }

            // Initialize on page load
            document.addEventListener('DOMContentLoaded', () => {
                toggleLanguage(currentLang);
            });
            </script>'''
    
    return html


def process_experiment_file(filepath: Path) -> bool:
    """
    Process a single experiment HTML file
    Returns True if successful
    """
    print(f"\n[PROCESSING] {filepath.name}")
    
    # Read file
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract glossary section
    start, end, glossary_html = extract_glossary_section(content)
    
    if not glossary_html:
        print(f"  [SKIP] No glossary found")
        return False
    
    # Extract terms
    terms = extract_terms(glossary_html)
    print(f"  [FOUND] {len(terms)} terms")
    
    if len(terms) == 0:
        print(f"  [SKIP] No terms extracted")
        return False
    
    # Generate bilingual glossary
    new_glossary = generate_bilingual_glossary(terms)
    
    # Replace in content
    new_content = content[:start] + new_glossary + content[end:]
    
    # Write back
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"  [SUCCESS] Updated with bilingual glossary")
    return True


def main():
    experiments_dir = Path(r"f:\AI CODING\= DAN PROJECTS\ib-subject-html-maker\IB-Physics\experiments")
    
    # Get all HTML files except index.html
    html_files = [f for f in experiments_dir.glob("*.html") if f.name != "index.html"]
    
    print(f"Found {len(html_files)} experiment files")
    print("=" * 60)
    
    success_count = 0
    skip_count = 0
    
    for filepath in sorted(html_files):
        if process_experiment_file(filepath):
            success_count += 1
        else:
            skip_count += 1
    
    print("\n" + "=" * 60)
    print(f"SUMMARY:")
    print(f"  Total files: {len(html_files)}")
    print(f"  Successfully updated: {success_count}")
    print(f"  Skipped: {skip_count}")
    print("=" * 60)


if __name__ == "__main__":
    main()
