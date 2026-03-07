#!/usr/bin/env python3
"""
Integrate Generated Images into HTML Files
Replaces IMAGE_PLACEHOLDER comments with actual <img> tags

Usage:
    python integrate_images.py --prompts prompts.json --images-dir ./images
    python integrate_images.py --prompts prompts.json --images-dir ./images --verify-only
"""

import os
import re
import json
import argparse
from pathlib import Path
from typing import List, Dict


def find_placeholder_in_html(html_content: str, placeholder_id: str) -> tuple:
    """
    Find IMAGE_PLACEHOLDER comment and associated div by ID
    
    Returns:
        (comment_start, comment_end, div_start, div_end) or (None, None, None, None)
    """
    # Find comment: <!-- IMAGE_PLACEHOLDER ... -->
    comment_pattern = rf'<!--\s*IMAGE_PLACEHOLDER\s*.*?id:\s*{re.escape(placeholder_id)}.*?-->'
    comment_match = re.search(comment_pattern, html_content, re.DOTALL)
    
    if not comment_match:
        return None, None, None, None
    
    comment_start = comment_match.start()
    comment_end = comment_match.end()
    
    # Find associated div: <div id="placeholder_id">...</div>
    # Look for div after the comment
    div_pattern = rf'<div[^>]*id="{re.escape(placeholder_id)}"[^>]*>.*?</div>'
    div_match = re.search(div_pattern, html_content[comment_end:], re.DOTALL)
    
    if div_match:
        div_start = comment_end + div_match.start()
        div_end = comment_end + div_match.end()
        return comment_start, comment_end, div_start, div_end
    
    return comment_start, comment_end, None, None


def generate_image_html(filename: str, alt_text: str, relative_path: str) -> str:
    """
    Generate <img> tag HTML
    
    Args:
        filename: Image filename
        alt_text: Alt text for accessibility
        relative_path: Relative path from HTML file to image
    """
    return f'''<div class="figure">
    <img src="{relative_path}" 
         alt="{alt_text}" 
         style="width: 100%; height: auto; border-radius: 8px; display: block;">
</div>'''


def integrate_image_into_html(html_path: Path, placeholder: Dict, images_dir: Path, base_dir: Path) -> Dict:
    """
    Integrate a single image into HTML file
    
    Returns:
        Result dictionary with status and details
    """
    result = {
        'html_file': str(html_path),
        'placeholder_id': placeholder['placeholder_id'],
        'filename': placeholder['filename'],
        'status': 'pending',
        'error': None
    }
    
    try:
        # Check if image exists
        image_path = images_dir / placeholder['filename']
        if not image_path.exists():
            result['status'] = 'failed'
            result['error'] = f"Image not found: {image_path}"
            return result
        
        # Read HTML content
        with open(html_path, 'r', encoding='utf-8') as f:
            html_content = f.read()
        
        # Find placeholder
        comment_start, comment_end, div_start, div_end = find_placeholder_in_html(
            html_content, 
            placeholder['placeholder_id']
        )
        
        if comment_start is None:
            result['status'] = 'failed'
            result['error'] = f"Placeholder comment not found: {placeholder['placeholder_id']}"
            return result
        
        # Calculate relative path from HTML file to image
        html_dir = html_path.parent
        try:
            relative_image_path = os.path.relpath(image_path, html_dir).replace('\\', '/')
        except ValueError:
            # Different drives on Windows
            relative_image_path = str(image_path).replace('\\', '/')
        
        # Generate alt text from filename
        alt_text = placeholder['filename'].replace('-', ' ').replace('.png', '').replace('.jpg', '').title()
        
        # Generate new HTML
        new_html = generate_image_html(placeholder['filename'], alt_text, relative_image_path)
        
        # Replace placeholder
        if div_start is not None and div_end is not None:
            # Replace both comment and div
            updated_content = (
                html_content[:comment_start] +
                new_html +
                html_content[div_end:]
            )
        else:
            # Replace just comment
            updated_content = (
                html_content[:comment_start] +
                new_html +
                html_content[comment_end:]
            )
        
        # Write updated HTML
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(updated_content)
        
        result['status'] = 'success'
        result['relative_path'] = relative_image_path
        
    except Exception as e:
        result['status'] = 'failed'
        result['error'] = str(e)
    
    return result


def verify_images_exist(prompts: List[Dict], images_dir: Path) -> Dict:
    """
    Verify which images exist in the images directory
    
    Returns:
        Dictionary with 'found' and 'missing' lists
    """
    found = []
    missing = []
    
    for prompt in prompts:
        image_path = images_dir / prompt['filename']
        if image_path.exists():
            found.append(prompt)
        else:
            missing.append(prompt)
    
    return {'found': found, 'missing': missing}


def main():
    parser = argparse.ArgumentParser(
        description='Integrate generated images into HTML files',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Integrate all images
  python integrate_images.py --prompts prompts.json --images-dir ./IB-Physics/images
  
  # Verify only (don't modify HTML)
  python integrate_images.py --prompts prompts.json --images-dir ./images --verify-only
  
  # Specify base directory
  python integrate_images.py --prompts prompts.json --images-dir ./images --base-dir ./IB-Physics
        """
    )
    
    parser.add_argument('--prompts', required=True, help='Prompts JSON file from extract_placeholders.py')
    parser.add_argument('--images-dir', required=True, help='Directory containing generated images')
    parser.add_argument('--base-dir', default='.', help='Base directory for HTML files (default: current dir)')
    parser.add_argument('--verify-only', action='store_true', help='Only verify images exist, do not modify HTML')
    parser.add_argument('--report', default='integration_report.json', help='Output report file')
    
    args = parser.parse_args()
    
    prompts_path = Path(args.prompts)
    images_dir = Path(args.images_dir)
    base_dir = Path(args.base_dir)
    
    if not prompts_path.exists():
        print(f"[ERROR] Prompts file not found: {prompts_path}")
        return 1
    
    if not images_dir.exists():
        print(f"[ERROR] Images directory not found: {images_dir}")
        return 1
    
    # Load prompts
    with open(prompts_path, 'r', encoding='utf-8') as f:
        prompts = json.load(f)
    
    print("=" * 60)
    print("IMAGE INTEGRATION")
    print("=" * 60)
    print(f"Prompts file: {prompts_path}")
    print(f"Images directory: {images_dir}")
    print(f"Base directory: {base_dir}")
    print(f"Total placeholders: {len(prompts)}")
    print(f"Verify only: {args.verify_only}")
    print("=" * 60)
    
    # Verify images exist
    verification = verify_images_exist(prompts, images_dir)
    found_count = len(verification['found'])
    missing_count = len(verification['missing'])
    
    print(f"\n[VERIFICATION]")
    print(f"  Found: {found_count}/{len(prompts)} images")
    print(f"  Missing: {missing_count}/{len(prompts)} images")
    
    if missing_count > 0:
        print(f"\n[MISSING IMAGES]")
        for prompt in verification['missing']:
            print(f"  - {prompt['filename']} (for {prompt['html_file']})")
    
    if args.verify_only:
        print(f"\n[VERIFY ONLY] Skipping HTML integration")
        return 0
    
    if found_count == 0:
        print(f"\n[ERROR] No images found. Cannot proceed with integration.")
        return 1
    
    # Integrate images
    print(f"\n[INTEGRATING] Processing {found_count} images...")
    results = []
    
    for prompt in verification['found']:
        html_path = base_dir / prompt['html_file']
        
        if not html_path.exists():
            results.append({
                'html_file': prompt['html_file'],
                'placeholder_id': prompt['placeholder_id'],
                'filename': prompt['filename'],
                'status': 'failed',
                'error': f"HTML file not found: {html_path}"
            })
            continue
        
        print(f"  Processing {prompt['filename']} → {prompt['html_file']}")
        result = integrate_image_into_html(html_path, prompt, images_dir, base_dir)
        results.append(result)
        
        if result['status'] == 'success':
            print(f"    ✓ Integrated successfully")
        else:
            print(f"    ✗ Failed: {result['error']}")
    
    # Generate report
    success_count = sum(1 for r in results if r['status'] == 'success')
    failed_count = sum(1 for r in results if r['status'] == 'failed')
    
    report = {
        'total_placeholders': len(prompts),
        'images_found': found_count,
        'images_missing': missing_count,
        'integrated': success_count,
        'failed': failed_count,
        'results': results,
        'missing_images': [p['filename'] for p in verification['missing']]
    }
    
    # Save report
    report_path = Path(args.report)
    with open(report_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    
    print(f"\n{'=' * 60}")
    print(f"[SUMMARY]")
    print(f"  Total placeholders: {len(prompts)}")
    print(f"  Images found: {found_count}")
    print(f"  Successfully integrated: {success_count}")
    print(f"  Failed: {failed_count}")
    print(f"  Missing images: {missing_count}")
    print(f"\n[REPORT] Saved to {report_path}")
    print(f"{'=' * 60}\n")
    
    if failed_count > 0:
        print("[FAILED INTEGRATIONS]")
        for result in results:
            if result['status'] == 'failed':
                print(f"  {result['filename']}: {result['error']}")
    
    return 0 if failed_count == 0 else 1


if __name__ == "__main__":
    exit(main())
