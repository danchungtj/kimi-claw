#!/usr/bin/env python3
"""
Chunked translation with resume capability.
Loads API keys from .env at project root.
DeepSeek primary, Silicon Flow fallback.
Progress saved after each chunk - interrupt anytime, resume with same command.
"""
import re
import json
import argparse
import requests
import time
from pathlib import Path

def load_api_keys():
    """Load API keys from .env file."""
    project_root = Path(__file__).resolve().parents[1]
    env_path = project_root / ".env"
    keys = {}
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if "=" in line and not line.startswith("#"):
                parts = line.split("=", 1)
                if len(parts) == 2:
                    keys[parts[0].strip()] = parts[1].strip()
    return keys

def translate_deepseek(text, api_key, max_retries=3):
    """Translate using DeepSeek API."""
    url = "https://api.deepseek.com/v1/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    payload = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "Translate Chinese to English. Preserve markdown. Output translation only."},
            {"role": "user", "content": text}
        ],
        "temperature": 0.1
    }
    for attempt in range(max_retries):
        try:
            resp = requests.post(url, headers=headers, json=payload, timeout=180)
            if resp.status_code == 200:
                return resp.json()["choices"][0]["message"]["content"]
            print(f"    DeepSeek error {resp.status_code}")
            time.sleep(5)
        except Exception as e:
            print(f"    DeepSeek failed: {e}")
            time.sleep(3)
    return None

def translate_siliconflow(text, api_key, max_retries=3):
    """Translate using Silicon Flow (DeepSeek-V3)."""
    url = "https://api.siliconflow.cn/v1/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    payload = {
        "model": "deepseek-ai/DeepSeek-V3",
        "messages": [
            {"role": "system", "content": "Translate Chinese to English. Preserve markdown. Output translation only."},
            {"role": "user", "content": text}
        ],
        "temperature": 0.1
    }
    for attempt in range(max_retries):
        try:
            resp = requests.post(url, headers=headers, json=payload, timeout=180)
            if resp.status_code == 200:
                return resp.json()["choices"][0]["message"]["content"]
            print(f"    SiliconFlow error {resp.status_code}")
            time.sleep(5)
        except Exception as e:
            print(f"    SiliconFlow failed: {e}")
            time.sleep(3)
    return None

def split_chunks(content, max_chars=1500):
    """Split content into manageable chunks."""
    lines = content.split('\n')
    chunks = []
    current = []
    size = 0
    for line in lines:
        line_len = len(line)
        if size + line_len > max_chars and current:
            chunks.append('\n'.join(current))
            current = [line]
            size = line_len
        else:
            current.append(line)
            size += line_len
    if current:
        chunks.append('\n'.join(current))
    return chunks

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--progress", default=None)
    args = parser.parse_args()
    
    input_path = Path(args.input)
    output_path = Path(args.output)
    progress_path = Path(args.progress) if args.progress else input_path.parent / ".progress.json"
    
    keys = load_api_keys()
    deepseek_key = keys.get("DEEPSEEK_API_KEY")
    silicon_key = keys.get("SILICON_FLOW_API_KEY")
    
    if not deepseek_key and not silicon_key:
        print("ERROR: No API keys in .env")
        return
    
    print(f"Input: {input_path}")
    print(f"Output: {output_path}")
    print(f"Progress: {progress_path}")
    
    content = input_path.read_text(encoding="utf-8")
    chunks = split_chunks(content)
    print(f"Total chunks: {len(chunks}")
    
    # Load progress
    completed = []
    if progress_path.exists():
        data = json.loads(progress_path.read_text(encoding="utf-8"))
        completed = data.get("completed", [])
        print(f"Resuming from chunk {len(completed)}/{len(chunks)}")
    
    for i in range(len(completed), len(chunks)):
        chunk = chunks[i]
        chinese_chars = len(re.findall(r'[\u4e00-\u9fff]', chunk))
        if chinese_chars < 30:
            print(f"[{i+1}/{len(chunks)} Skip (English)")
            completed.append(chunk)
        else:
            print(f"[{i+1}/{len(chunks)} {len(chunk)} chars ({chinese_chars} Chinese)...")
            result = translate_deepseek(chunk, deepseek_key) if deepseek_key else None
            if not result and silicon_key:
                print("    Falling back to Silicon Flow...")
                result = translate_siliconflow(chunk, silicon_key)
            if result:
                completed.append(result)
                print("    OK")
            else:
                print("    FAILED - keeping original")
                completed.append(chunk)
        
        # Save progress
        progress_path.write_text(json.dumps({"completed": completed}, ensure_ascii=False)
        time.sleep(1)
    
    # Save final
    output_path.write_text('\n'.join(completed), encoding="utf-8")
    print(f"\nSaved: {output_path}")
    try:
        progress_path.unlink()
    except:
        pass
    print("Done!")

if __name__ == "__main__":
    main()
