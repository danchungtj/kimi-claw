#!/usr/bin/env python3
"""
Batch translate markdown from Chinese to English using DeepSeek API.
Processes in chunks to handle large documents.
"""
import os
import re
import json
import requests
import time
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent

def load_api_key():
    env_path = PROJECT_ROOT / ".env"
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("DEEPSEEK_API_KEY="):
                return line.split("=", 1)[1].strip()
    return None

def translate_text(text, api_key, max_retries=3):
    """Translate Chinese text to English using DeepSeek API."""
    url = "https://api.deepseek.com/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "deepseek-chat",
        "messages": [
            {
                "role": "system",
                "content": "You are a professional financial document translator. Translate the following Chinese text to English. Preserve all formatting including markdown syntax, tables, and structure. Only output the translation, nothing else."
            },
            {
                "role": "user", 
                "content": text
            }
        ],
        "temperature": 0.1
    }
    
    for attempt in range(max_retries):
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=120)
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            elif response.status_code == 429:
                wait_time = (attempt + 1) * 10
                print(f"  Rate limited, waiting {wait_time}s...")
                time.sleep(wait_time)
            else:
                print(f"  Error {response.status_code}: {response.text[:200]}")
        except Exception as e:
            print(f"  Attempt {attempt + 1} failed: {e}")
            time.sleep(3)
    
    return None

def split_into_chunks(content, max_chars=2000):
    """Split content into manageable chunks for translation."""
    lines = content.split('\n')
    chunks = []
    current_chunk = []
    current_size = 0
    
    for line in lines:
        line_size = len(line)
        if current_size + line_size > max_chars and current_chunk:
            chunks.append('\n'.join(current_chunk))
            current_chunk = [line]
            current_size = line_size
        else:
            current_chunk.append(line)
            current_size += line_size
    
    if current_chunk:
        chunks.append('\n'.join(current_chunk))
    
    return chunks

def translate_markdown(input_path, output_path, api_key):
    """Translate entire markdown file."""
    print(f"Reading: {input_path}")
    content = Path(input_path).read_text(encoding="utf-8")
    
    # Split into chunks
    chunks = split_into_chunks(content, max_chars=1500)
    print(f"Total chunks to translate: {len(chunks)}")
    
    translated_chunks = []
    for i, chunk in enumerate(chunks, 1):
        # Skip if mostly English
        chinese_chars = len(re.findall(r'[\u4e00-\u9fff]', chunk))
        if chinese_chars < 50:  # Less than 50 Chinese characters, likely mostly English
            print(f"  [{i}/{len(chunks)}] Skipping (mostly English)")
            translated_chunks.append(chunk)
            continue
            
        print(f"  [{i}/{len(chunks)}] Translating {len(chunk)} chars ({chinese_chars} Chinese)...")
        translated = translate_text(chunk, api_key)
        
        if translated:
            translated_chunks.append(translated)
        else:
            print(f"  WARNING: Translation failed, keeping original")
            translated_chunks.append(chunk)
        
        # Rate limiting
        time.sleep(1)
    
    # Combine and save
    final_content = '\n'.join(translated_chunks)
    Path(output_path).write_text(final_content, encoding="utf-8")
    print(f"\nSaved: {output_path}")

if __name__ == "__main__":
    api_key = load_api_key()
    if not api_key:
        print("ERROR: DEEPSEEK_API_KEY not found in .env")
        exit(1)
    
    input_file = SCRIPT_DIR / "IPO-Prospectus.md"
    output_file = SCRIPT_DIR / "IPO-Prospectus-English.md"
    
    translate_markdown(input_file, output_file, api_key)
    print("\nDone!")
