#!/usr/bin/env python3
"""
Extract Image Placeholders from HTML Files
Scans HTML files for IMAGE_PLACEHOLDER comments and generates prompts.json

Usage:
    python extract_placeholders.py --html-dir ./IB-Physics --output prompts.json
    python extract_placeholders.py --html-dir ./IB-Physics --recursive
"""

import os
import re
import json
import argparse
from pathlib import Path
from typing import List, Dict


def extract_placeholder_from_comment(comment_text: str, html_file: str, line_num: int) -> Dict:
    """
    Extract placeholder data from IMAGE_PLACEHOLDER comment
    
    Expected format:
    <!-- IMAGE_PLACEHOLDER
    id: img-projectile-motion
    filename: projectile-motion-diagram.png
    prompt: Educational physics diagram...
    -->
    """
    lines = comment_text.strip().split('\n')
    
    # Parse fields
    data = {
        'html_file': html_file,
        'line_number': line_num,
        'id': None,
        'filename': None,
        'prompt': None
    }
    
    current_field = None
    prompt_lines = []
    
    for line in lines:
        line = line.strip()
        
        # Skip IMAGE_PLACEHOLDER header
        if 'IMAGE_PLACEHOLDER' in line:
            continue
        
        # Parse id: field
        if line.startswith('id:'):
            data['id'] = line.replace('id:', '').strip()
            current_field = 'id'
        
        # Parse filename: field
        elif line.startswith('filename:'):
            data['filename'] = line.replace('filename:', '').strip()
            current_field = 'filename'
        
        # Parse prompt: field (can be multi-line)
        elif line.startswith('prompt:'):
            prompt_text = line.replace('prompt:', '').strip()
            if prompt_text:
                prompt_lines.append(prompt_text)
            current_field = 'prompt'
        
        # Continue multi-line prompt
        elif current_field == 'prompt' and line:
            prompt_lines.append(line)
    
    # Join prompt lines
    if prompt_lines:
        data['prompt'] = '\n'.join(prompt_lines)
    
    return data


def scan_html_file(html_path: Path, base_dir: Path) -> List[Dict]:
    """
    Scan a single HTML file for IMAGE_PLACEHOLDER comments
    
    Returns:
        List of placeholder dictionaries
    """
    placeholders = []
    
    try:
        with open(html_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Find all IMAGE_PLACEHOLDER comments
        # Pattern: <!-- IMAGE_PLACEHOLDER ... -->
        pattern = r'<!--\s*IMAGE_PLACEHOLDER\s*(.*?)-->'
        matches = re.finditer(pattern, content, re.DOTALL)
        
        for match in matches:
            comment_text = match.group(1)
            line_num = content[:match.start()].count('\n') + 1
            
            # Get relative path from base directory
            relative_path = html_path.relative_to(base_dir).as_posix()
            
            placeholder = extract_placeholder_from_comment(
                comment_text, 
                relative_path, 
                line_num
            )
            
            # Validate required fields
            if placeholder['id'] and placeholder['filename'] and placeholder['prompt']:
                placeholders.append(placeholder)
            else:
                print(f"[WARNING] Incomplete placeholder in {relative_path}:{line_num}")
                print(f"  Missing: {[k for k, v in placeholder.items() if v is None and k in ['id', 'filename', 'prompt']]}")
    
    except Exception as e:
        print(f"[ERROR] Failed to scan {html_path}: {e}")
    
    return placeholders


def scan_directory(html_dir: Path, recursive: bool = True) -> List[Dict]:
    """
    Scan directory for HTML files with IMAGE_PLACEHOLDER comments
    
    Returns:
        List of all placeholders found
    """
    all_placeholders = []
    
    # Find all HTML files
    if recursive:
        html_files = list(html_dir.rglob('*.html'))
    else:
        html_files = list(html_dir.glob('*.html'))
    
    print(f"[SCANNING] Found {len(html_files)} HTML files")
    
    for html_file in html_files:
        placeholders = scan_html_file(html_file, html_dir)
        if placeholders:
            print(f"[FOUND] {len(placeholders)} placeholder(s) in {html_file.relative_to(html_dir)}")
            all_placeholders.extend(placeholders)
    
    return all_placeholders


def generate_prompts_json(placeholders: List[Dict], output_dir: Path) -> List[Dict]:
    """
    Generate prompts.json format for heartbeat_batch_generate.py
    
    Adds target_path field for each placeholder
    """
    prompts = []
    
    for p in placeholders:
        # Determine target path (same directory as HTML file)
        html_path = Path(p['html_file'])
        html_dir = html_path.parent
        
        # Target path: {html_dir}/images/{filename}
        if html_dir == Path('.'):
            target_path = f"images/{p['filename']}"
        else:
            target_path = f"{html_dir}/images/{p['filename']}"
        
        prompts.append({
            'html_file': p['html_file'],
            'placeholder_id': p['id'],
            'filename': p['filename'],
            'prompt': p['prompt'],
            'target_path': target_path,
            'line_number': p['line_number']
        })
    
    return prompts


def main():
    parser = argparse.ArgumentParser(
        description='Extract image placeholders from HTML files',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Example HTML placeholder format:
  <!-- IMAGE_PLACEHOLDER
  id: img-projectile-motion
  filename: projectile-motion-diagram.png
  prompt: Educational physics projectile motion diagram. 16:9 landscape.
  LAYOUT:
  - Parabolic trajectory
  LABELS:
  - "Initial velocity"
  - "Range R"
  -->
  <div id="img-projectile-motion">
      <p>[Image: Generating...]</p>
  </div>

Usage:
  python extract_placeholders.py --html-dir ./IB-Physics
  python extract_placeholders.py --html-dir ./IB-Physics --output my_prompts.json
        """
    )
    
    parser.add_argument('--html-dir', required=True, help='Directory containing HTML files')
    parser.add_argument('--output', default='prompts.json', help='Output prompts file (default: prompts.json)')
    parser.add_argument('--recursive', action='store_true', default=True, help='Scan subdirectories (default: True)')
    parser.add_argument('--no-recursive', dest='recursive', action='store_false', help='Do not scan subdirectories')
    
    args = parser.parse_args()
    
    html_dir = Path(args.html_dir)
    
    if not html_dir.exists():
        print(f"[ERROR] Directory not found: {html_dir}")
        return 1
    
    print("=" * 60)
    print("IMAGE PLACEHOLDER EXTRACTION")
    print("=" * 60)
    print(f"HTML Directory: {html_dir}")
    print(f"Recursive: {args.recursive}")
    print(f"Output: {args.output}")
    print("=" * 60)
    
    # Scan for placeholders
    placeholders = scan_directory(html_dir, args.recursive)
    
    if not placeholders:
        print("\n[WARNING] No IMAGE_PLACEHOLDER comments found")
        print("\nExpected format:")
        print("<!-- IMAGE_PLACEHOLDER")
        print("id: img-example")
        print("filename: example.png")
        print("prompt: Your detailed prompt here")
        print("-->")
        return 1
    
    # Generate prompts.json
    prompts = generate_prompts_json(placeholders, html_dir)
    
    # Save to file
    output_path = Path(args.output)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(prompts, f, indent=2, ensure_ascii=False)
    
    print(f"\n{'=' * 60}")
    print(f"[SUCCESS] Extracted {len(prompts)} placeholders")
    print(f"[SAVED] {output_path}")
    print(f"{'=' * 60}\n")
    
    # Summary by HTML file
    files_with_placeholders = {}
    for p in prompts:
        html_file = p['html_file']
        if html_file not in files_with_placeholders:
            files_with_placeholders[html_file] = 0
        files_with_placeholders[html_file] += 1
    
    print("Summary by file:")
    for html_file, count in sorted(files_with_placeholders.items()):
        print(f"  {html_file}: {count} placeholder(s)")
    
    print(f"\nNext step:")
    print(f"  python heartbeat_batch_generate.py --prompts {args.output} --output-dir ./images")
    
    return 0


if __name__ == "__main__":
    exit(main())
