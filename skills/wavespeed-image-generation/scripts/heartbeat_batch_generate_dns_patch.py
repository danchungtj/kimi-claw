#!/usr/bin/env python3
"""
WaveSpeed Heartbeat Batch Generator (DNS-Patched)
Submits image generation requests in batches and polls with heartbeat to check completion

This version patches the DNS issue by using IP address directly with Host header
"""

import os
import sys
import json
import time
import argparse
import requests
from pathlib import Path
from datetime import datetime

# Monkey-patch the wavespeed SDK to use IP instead of hostname
import wavespeed.api.client as wavespeed_client

original_post = requests.post
original_get = requests.get

def patched_post(url, **kwargs):
    """Replace api.wavespeed.ai with IP address"""
    if 'api.wavespeed.ai' in url:
        url = url.replace('https://api.wavespeed.ai', 'https://49.51.190.24')
        if 'headers' not in kwargs:
            kwargs['headers'] = {}
        kwargs['headers']['Host'] = 'api.wavespeed.ai'
        kwargs['verify'] = False  # Disable SSL verification for IP connection
    return original_post(url, **kwargs)

def patched_get(url, **kwargs):
    """Replace api.wavespeed.ai with IP address"""
    if 'api.wavespeed.ai' in url:
        url = url.replace('https://api.wavespeed.ai', 'https://49.51.190.24')
        if 'headers' not in kwargs:
            kwargs['headers'] = {}
        kwargs['headers']['Host'] = 'api.wavespeed.ai'
        kwargs['verify'] = False  # Disable SSL verification for IP connection
    return original_get(url, **kwargs)

# Apply monkey patch
requests.post = patched_post
requests.get = patched_get

# Now import Client after patching
from wavespeed import Client


def load_api_key():
    """Load WaveSpeed API key from environment"""
    api_key = os.getenv('WAVESPEED_API_KEY')
    if not api_key:
        print("[ERROR] WAVESPEED_API_KEY not found in environment variables")
        print("[INFO] Add to .env file: WAVESPEED_API_KEY=your_key_here")
        sys.exit(1)
    return api_key


def load_prompts(prompts_file):
    """Load prompts from JSON file"""
    prompts_path = Path(prompts_file)
    
    if not prompts_path.exists():
        print(f"[ERROR] Prompts file not found: {prompts_file}")
        sys.exit(1)
    
    with open(prompts_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        if isinstance(data, list):
            return data
    
    print(f"[ERROR] Invalid prompts file format")
    sys.exit(1)


def submit_batch(client, prompts_batch, width=1920, height=1080, steps=20, guidance=7.5):
    """Submit a batch of prompts to WaveSpeed API"""
    results = []
    
    for item in prompts_batch:
        filename = item['filename']
        prompt = item['prompt']
        
        print(f"\n[SUBMITTING] {filename}")
        print(f"[PROMPT] {prompt[:80]}...")
        
        try:
            result = client.run(
                model="google/nano-banana-pro/text-to-image",
                input={
                    "prompt": prompt,
                    "width": width,
                    "height": height,
                    "num_inference_steps": steps,
                    "guidance_scale": guidance
                }
            )
            
            if isinstance(result, dict) and 'outputs' in result:
                url = result['outputs'][0]
                print(f"[QUEUED] URL: {url}")
                
                results.append({
                    "filename": filename,
                    "prompt": prompt,
                    "url": url,
                    "status": "queued",
                    "submitted_at": datetime.now().isoformat(),
                    "downloaded": False
                })
            else:
                print(f"[ERROR] Unexpected result: {result}")
                results.append({
                    "filename": filename,
                    "prompt": prompt,
                    "url": None,
                    "status": "failed",
                    "error": "Unexpected API response",
                    "downloaded": False
                })
        
        except Exception as e:
            print(f"[ERROR] Submission failed: {e}")
            results.append({
                "filename": filename,
                "prompt": prompt,
                "url": None,
                "status": "failed",
                "error": str(e),
                "downloaded": False
            })
    
    return results


def try_download(url, output_path, timeout=30):
    """Try to download an image from URL"""
    try:
        # Apply same DNS patch to download URL
        if 'api.wavespeed.ai' in url:
            url = url.replace('api.wavespeed.ai', '49.51.190.24')
            headers = {'Host': 'api.wavespeed.ai'}
        else:
            headers = {}
            
        response = requests.get(url, timeout=timeout, headers=headers)
        response.raise_for_status()
        
        with open(output_path, 'wb') as f:
            f.write(response.content)
        
        file_size_kb = len(response.content) / 1024
        return True, file_size_kb, None
    
    except requests.exceptions.Timeout:
        return False, None, "Timeout"
    except requests.exceptions.RequestException as e:
        return False, None, str(e)
    except Exception as e:
        return False, None, f"Unexpected error: {e}"


def poll_and_download(tasks, output_dir, poll_interval=180, max_retries=5):
    """Poll tasks and download images when ready"""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    pending_tasks = [t for t in tasks if t['status'] == 'queued']
    completed = 0
    total = len(pending_tasks)
    
    print(f"\n{'='*60}")
    print(f"POLLING {total} QUEUED IMAGES")
    print(f"Poll interval: {poll_interval}s ({poll_interval/60:.1f} minutes)")
    print(f"{'='*60}\n")
    
    retry_counts = {task['filename']: 0 for task in pending_tasks}
    
    while pending_tasks:
        print(f"\n[HEARTBEAT] {datetime.now().strftime('%H:%M:%S')} - Checking {len(pending_tasks)} pending images...")
        
        for task in pending_tasks[:]:
            filename = task['filename']
            url = task['url']
            output_file = output_path / filename
            
            success, file_size_kb, error = try_download(url, output_file, timeout=30)
            
            if success:
                print(f"[DOWNLOADED] {filename} ({file_size_kb:.1f} KB)")
                task['status'] = 'completed'
                task['downloaded'] = True
                task['file_size_kb'] = file_size_kb
                pending_tasks.remove(task)
                completed += 1
            else:
                retry_counts[filename] += 1
                
                if retry_counts[filename] >= max_retries:
                    print(f"[FAILED] {filename} - Max retries ({max_retries}) exceeded. Error: {error}")
                    task['status'] = 'failed'
                    task['error'] = f"Max retries exceeded. Last error: {error}"
                    pending_tasks.remove(task)
                else:
                    print(f"[PENDING] {filename} - Not ready yet (attempt {retry_counts[filename]}/{max_retries}). Error: {error}")
        
        print(f"\n[PROGRESS] {completed}/{total} completed, {len(pending_tasks)} pending")
        
        if pending_tasks:
            print(f"[WAITING] Next poll in {poll_interval}s ({poll_interval/60:.1f} minutes)...")
            time.sleep(poll_interval)
    
    print(f"\n{'='*60}")
    print(f"[COMPLETE] All images processed: {completed}/{total} successful")
    print(f"{'='*60}\n")


def save_progress(tasks, progress_file):
    """Save task progress to JSON file"""
    with open(progress_file, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, indent=2)
    print(f"[SAVED] Progress saved to {progress_file}")


def main():
    parser = argparse.ArgumentParser(description='WaveSpeed Heartbeat Batch Generator (DNS-Patched)')
    
    parser.add_argument('--prompts', required=True, help='Path to prompts JSON file')
    parser.add_argument('--output-dir', default='./images', help='Output directory')
    parser.add_argument('--batch-size', type=int, default=3, help='Prompts per batch')
    parser.add_argument('--poll-interval', type=int, default=180, help='Seconds between polls')
    parser.add_argument('--max-retries', type=int, default=5, help='Max download attempts')
    parser.add_argument('--width', type=int, default=1920, help='Image width')
    parser.add_argument('--height', type=int, default=1080, help='Image height')
    parser.add_argument('--steps', type=int, default=20, help='Inference steps')
    parser.add_argument('--guidance', type=float, default=7.5, help='Guidance scale')
    parser.add_argument('--progress-file', default='wavespeed_progress.json', help='Progress file')
    
    args = parser.parse_args()
    
    print("[INFO] DNS patch applied - using IP 49.51.190.24 with Host header")
    
    # Initialize client
    api_key = load_api_key()
    client = Client(api_key=api_key)
    
    # Load prompts
    prompts = load_prompts(args.prompts)
    print(f"[LOADED] {len(prompts)} prompts from {args.prompts}")
    
    all_tasks = []
    
    # Submit in batches
    for i in range(0, len(prompts), args.batch_size):
        batch = prompts[i:i + args.batch_size]
        batch_num = i // args.batch_size + 1
        total_batches = (len(prompts) + args.batch_size - 1) // args.batch_size
        
        print(f"\n{'='*60}")
        print(f"BATCH {batch_num}/{total_batches} - Submitting {len(batch)} prompts")
        print(f"{'='*60}")
        
        batch_tasks = submit_batch(
            client, batch,
            width=args.width,
            height=args.height,
            steps=args.steps,
            guidance=args.guidance
        )
        
        all_tasks.extend(batch_tasks)
        save_progress(all_tasks, args.progress_file)
        
        if i + args.batch_size < len(prompts):
            print(f"\n[WAITING] 10s before next batch...")
            time.sleep(10)
    
    # Poll and download
    poll_and_download(
        all_tasks,
        args.output_dir,
        poll_interval=args.poll_interval,
        max_retries=args.max_retries
    )
    
    save_progress(all_tasks, args.progress_file)
    
    # Summary
    completed = sum(1 for t in all_tasks if t.get('downloaded'))
    failed = sum(1 for t in all_tasks if t['status'] == 'failed')
    
    print(f"\n{'='*60}")
    print(f"FINAL SUMMARY")
    print(f"{'='*60}")
    print(f"Total: {len(all_tasks)}")
    print(f"Completed: {completed}")
    print(f"Failed: {failed}")
    print(f"{'='*60}\n")
    
    if failed > 0:
        print("[FAILED IMAGES]")
        for task in all_tasks:
            if task['status'] == 'failed':
                print(f"  - {task['filename']}: {task.get('error', 'Unknown error')}")


if __name__ == "__main__":
    main()
