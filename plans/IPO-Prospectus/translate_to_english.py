#!/usr/bin/env python3
"""
Batch translate markdown from Chinese to English.
Try DeepSeek first, fallback to Silicon Flow.
Saves progress after each chunk - can resume if interrupted.
"""
import os
import re
import json
import requests
import time
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent
PROGRESS_FILE = SCRIPT_DIR / "translation_progress.json"

def load_api_keys():
    """Load API keys from .env file."""
    env_path = PROJECT_ROOT / ".env"
    keys = {}
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if "=" in line and not line.startswith("#"):
                parts = line.split("=", 1)
                if len(parts) == 2:
                    keys[parts[0].strip()] = parts[1].strip()
    return keys

def translate_with_deepseek(text, api_key, max_retries=3):
    """Translate using DeepSeek API."""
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
            response = requests.post(url, headers=headers, json=payload, timeout=180)
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            elif response.status_code == 429:
                print(f"    Rate limited, waiting...")
                time.sleep(15)
            else:
                print(f"    Error {response.status_code}")
        except Exception as e:
            print(f"    Failed: {e}")
            time.sleep(5)
    return None

def translate_with_siliconflow(text, api_key, max_retries=3):
    """Translate using Silicon Flow (DeepSeek-V3)."""
    url = "https://api.siliconflow.cn/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "deepseek-ai/DeepSeek-V3",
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
            response = requests.post(url, headers=headers, json=payload, timeout=180)
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            elif response.status_code == 429:
                print(f"    Rate limited, waiting...")
                time.sleep(15)
            else:
                print(f"    Error {response.status_code}")
        except Exception as e:
            print(f"    Failed: {e}")
            time.sleep(5)
    return None

def split_into_chunks(content, max_chars=1500):
    """Split content into manageable chunks."""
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

def load_progress():
    """Load saved progress."""
    if PROGRESS_FILE.exists():
        with open(PROGRESS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"completed": [], "chunks": []}

def save_progress(completed, chunks):
    """Save progress after each chunk."""
    with open(PROGRESS_FILE, 'w', encoding='utf-8') as f:
        json.dump({"completed": completed, "chunks": chunks}, f, ensure_ascii=False, indent=2)

def translate_markdown(input_path, output_path):
    """Translate markdown with auto-retry on different APIs."""
    keys = load_api_keys()
    
    deepseek_key = keys.get("DEEPSEEK_API_KEY")
    siliconflow_key = keys.get("SILICON_FLOW_API_KEY")
    
    if not deepseek_key and not siliconflow_key:
        print("ERROR: No API keys found in .env")
        return
    
    print(f"Reading: {input_path}")
    content = Path(input_path).read_text(encoding="utf-8")
    
    chunks = split_into_chunks(content, max_chars=1500)
    print(f"Total chunks to translate: {len(chunks)}")
    
    progress = load_progress()
    completed = progress.get("completed", [])
    
    start_idx = len(completed)
    if start_idx > 0:
        print(f"Resuming from chunk {start_idx + 1}/{len(chunks)}")
    
    for i, chunk in enumerate(chunks[start_idx:], start_idx + 1):
        chinese_chars = len(re.findall(r'[\u4e00-\u9fff]', chunk))
        if chinese_chars < 50:
            print(f"  [{i}/{len(chunks)}] Skipping (mostly English)")
            completed.append(chunk)
        else:
            print(f"  [{i}/{len(chunks)}] Translating {len(chunk)} chars ({chinese_chars} Chinese)...")
            
            translated = None
            
            # Try DeepSeek first
            if deepseek_key:
                print(f"    Trying DeepSeek...")
                translated = translate_with_deepseek(chunk, deepseek_key)
            
            # Fallback to Silicon Flow
            if not translated and siliconflow_key:
                print(f"    Trying Silicon Flow...")
                translated = translate_with_siliconflow(chunk, siliconflow_key)
            
            if translated:
                completed.append(translated)
                print(f"    Success!")
            else:
                print(f"    WARNING: All APIs failed, keeping original")
                completed.append(chunk)
        
        save_progress(completed, chunks)
        time.sleep(1)
    
    # Save final
    final_content = '\n'.join(completed)
    Path(output_path).write_text(final_content, encoding="utf-8")
    print(f"\nSaved: {output_path}")
    
    if PROGRESS_FILE.exists():
        PROGRESS_FILE.unlink()
        print("Progress file cleaned up")

if __name__ == "__main__":
    input_file = SCRIPT_DIR / "IPO-Prospectus.md"
    output_file = SCRIPT_DIR / "IPO-Prospectus-English.md"
    
    print(f"Output: {output_file}")
    print(f"Progress: {PROGRESS_FILE}")
    print()
    
    translate_markdown(input_file, output_file)
    print("\nDone!")
