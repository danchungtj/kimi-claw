#!/usr/bin/env python3
"""Extract all image placeholder prompts from IB English B HTML pages."""
import os, re, json

base = r'e:\AI CODING\= DAN PROJECTS\ib-subject-html-maker\IB-EnglishB'
results = []

for fname in sorted(os.listdir(base)):
    if not fname.endswith('.html'):
        continue
    fpath = os.path.join(base, fname)
    with open(fpath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if 'class="image-placeholder"' in line:
            desc = ''
            prompt = ''
            size_tag = ''
            start_line = i + 1
            
            # Scan forward for content (max 15 lines)
            for j in range(i+1, min(i+15, len(lines))):
                s = lines[j].strip()
                
                # Description from <p> tag
                pm = re.search(r'<p>(.*?)</p>', s)
                if pm and not desc:
                    desc = pm.group(1).strip()
                
                # Prompt text - may span multiple lines
                if 'class="prompt"' in s:
                    # Get text after class="prompt">
                    prompt_match = re.search(r'class="prompt">(.*)', s)
                    if prompt_match:
                        prompt_text = prompt_match.group(1)
                        # Check if prompt continues on next lines
                        k = j + 1
                        while k < len(lines) and '</span>' not in lines[k-1] and '</div>' not in lines[k-1]:
                            prompt_text += ' ' + lines[k].strip()
                            k += 1
                        # Clean up
                        prompt_text = re.sub(r'</span>.*', '', prompt_text)
                        prompt_text = re.sub(r'</div>.*', '', prompt_text)
                        prompt_text = prompt_text.strip()
                        prompt_text = re.sub(r'^WaveSpeed Prompt:\s*', '', prompt_text)
                        prompt_text = prompt_text.strip('"').strip()
                        prompt = prompt_text
                
                # Size tag
                sm = re.search(r'class="size-tag">(.*?)</span>', s)
                if sm:
                    size_tag = sm.group(1).strip()
            
            if prompt:
                results.append({
                    'file': fname,
                    'line': start_line,
                    'description': desc,
                    'prompt': prompt,
                    'size_tag': size_tag
                })
        i += 1

print(f'Total placeholders found: {len(results)}')
for r in results:
    print(f"\n--- {r['file']}:{r['line']} ---")
    print(f"  Desc: {r['description'][:80]}")
    print(f"  Prompt: {r['prompt'][:120]}...")

# Save full JSON
out = os.path.join(base, 'image_audit_raw.json')
with open(out, 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2, ensure_ascii=False)
print(f"\nSaved to {out}")
