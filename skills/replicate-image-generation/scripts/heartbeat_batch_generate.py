#!/usr/bin/env python3
"""
Replicate Heartbeat Batch Generator
Submits image generation requests in batches and polls with heartbeat to check completion

Matches the WaveSpeed heartbeat_batch_generate_dns_patch.py methodology:
- Submits in batches (default: 3 at a time)
- Polls for completion (default: every 180 seconds)
- Auto-downloads images when ready
- Saves progress to resume interrupted sessions

Usage:
    python heartbeat_batch_generate.py --prompts prompts.json --output-dir ./images
    python heartbeat_batch_generate.py --prompts prompts.json --output-dir ./images --batch-size 3 --poll-interval 180
"""

import os
import sys
import json
import time
import argparse
import requests
from pathlib import Path
from datetime import datetime


def load_api_token():
    """Load Replicate API token from environment"""
    token = os.getenv('REPLICATE_API_TOKEN')
    if not token:
        print("[ERROR] REPLICATE_API_TOKEN not found in environment variables")
        print("[INFO] Add to .env file: REPLICATE_API_TOKEN=r8_xxxxxxxx...")
        sys.exit(1)
    return token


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
    
    print("[ERROR] Invalid prompts file format. Expected JSON array.")
    sys.exit(1)


def create_prediction(token, prompt, width=1920, height=1080, steps=20, guidance=7.5):
    """Create a prediction on Replicate API"""
    headers = {
        "Authorization": f"Token {token}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "google/nano-banana-pro",
        "input": {
            "prompt": prompt,
            "width": width,
            "height": height,
            "num_inference_steps": steps,
            "guidance_scale": guidance,
            "aspect_ratio": "16:9",
            "output_format": "png"
        }
    }
    
    response = requests.post(
        "https://api.replicate.com/v1/predictions",
        headers=headers,
        json=payload,
        timeout=30
    )
    response.raise_for_status()
    return response.json()


def get_prediction(token, prediction_id):
    """Get current status of a prediction"""
    headers = {"Authorization": f"Token {token}"}
    url = f"https://api.replicate.com/v1/predictions/{prediction_id}"
    
    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()
    return response.json()


def download_image(image_url, output_path, timeout=60):
    """Download image from URL to file"""
    response = requests.get(image_url, timeout=timeout)
    response.raise_for_status()
    
    with open(output_path, 'wb') as f:
        f.write(response.content)
    
    file_size_kb = len(response.content) / 1024
    return file_size_kb


def submit_batch(token, prompts_batch, width=1920, height=1080, steps=20, guidance=7.5):
    """Submit a batch of prompts to Replicate API"""
    results = []
    
    for item in prompts_batch:
        filename = item['filename']
        prompt = item['prompt']
        
        print(f"\n[SUBMITTING] {filename}")
        print(f"[PROMPT] {prompt[:80]}...")
        
        try:
            prediction = create_prediction(token, prompt, width, height, steps, guidance)
            prediction_id = prediction['id']
            status = prediction['status']
            
            print(f"[QUEUED] Prediction ID: {prediction_id} (status: {status})")
            
            results.append({
                "filename": filename,
                "prompt": prompt,
                "prediction_id": prediction_id,
                "status": status,
                "submitted_at": datetime.now().isoformat(),
                "downloaded": False
            })
        
        except Exception as e:
            print(f"[ERROR] Submission failed: {e}")
            results.append({
                "filename": filename,
                "prompt": prompt,
                "prediction_id": None,
                "status": "failed",
                "error": str(e),
                "downloaded": False
            })
    
    return results


def poll_and_download(token, tasks, output_dir, poll_interval=180, max_retries=5):
    """Poll tasks and download images when ready"""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    pending_tasks = [t for t in tasks if t['status'] not in ['succeeded', 'failed', 'canceled']]
    completed = 0
    total = len(pending_tasks)
    
    print(f"\n{'='*60}")
    print(f"POLLING {total} QUEUED IMAGES")
    print(f"Poll interval: {poll_interval}s ({poll_interval/60:.1f} minutes)")
    print(f"{'='*60}\n")
    
    retry_counts = {task['filename']: 0 for task in pending_tasks}
    
    while pending_tasks:
        print(f"\n[HEARTBEAT] {datetime.now().strftime('%H:%M:%S')} — Checking {len(pending_tasks)} pending images...")
        
        for task in pending_tasks[:]:
            filename = task['filename']
            prediction_id = task['prediction_id']
            
            if not prediction_id:
                print(f"[SKIP] {filename} — no prediction ID")
                pending_tasks.remove(task)
                continue
            
            try:
                prediction = get_prediction(token, prediction_id)
                status = prediction['status']
                task['status'] = status
                
                if status == 'succeeded':
                    output = prediction.get('output')
                    if output:
                        image_url = output[0] if isinstance(output, list) else output
                        output_file = output_path / filename
                        
                        try:
                            file_size_kb = download_image(image_url, output_file)
                            print(f"[DOWNLOADED] {filename} ({file_size_kb:.1f} KB)")
                            task['downloaded'] = True
                            task['file_size_kb'] = file_size_kb
                            pending_tasks.remove(task)
                            completed += 1
                        except Exception as e:
                            retry_counts[filename] += 1
                            if retry_counts[filename] >= max_retries:
                                print(f"[FAILED] {filename} — max retries exceeded ({e})")
                                task['status'] = 'download_failed'
                                pending_tasks.remove(task)
                            else:
                                print(f"[RETRY {retry_counts[filename]}/{max_retries}] {filename} — download failed: {e}")
                    else:
                        print(f"[ERROR] {filename} — no output URL")
                        pending_tasks.remove(task)
                
                elif status == 'failed':
                    error = prediction.get('error', 'Unknown error')
                    print(f"[FAILED] {filename} — {error}")
                    task['error'] = error
                    pending_tasks.remove(task)
                
                elif status == 'canceled':
                    print(f"[CANCELED] {filename}")
                    pending_tasks.remove(task)
                
                else:
                    print(f"[PENDING] {filename} — {status}")
            
            except Exception as e:
                print(f"[ERROR] {filename} — poll failed: {e}")
        
        if pending_tasks:
            print(f"\n[INFO] {completed}/{total} completed. {len(pending_tasks)} remaining.")
            print(f"[SLEEPING] Next check in {poll_interval}s...")
            time.sleep(poll_interval)
    
    print(f"\n{'='*60}")
    print(f"ALL TASKS COMPLETE — {completed}/{total} downloaded")
    print(f"{'='*60}")
    
    return tasks


def save_progress(tasks, progress_file):
    """Save progress to JSON file"""
    with open(progress_file, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)
    print(f"[PROGRESS] Saved to {progress_file}")


def main():
    parser = argparse.ArgumentParser(description='Batch generate images using Replicate API with heartbeat polling')
    parser.add_argument('--prompts', required=True, help='Path to prompts JSON file')
    parser.add_argument('--output-dir', default='./images', help='Output directory for images (default: ./images)')
    parser.add_argument('--batch-size', type=int, default=3, help='Number of prompts to submit per batch (default: 3)')
    parser.add_argument('--poll-interval', type=int, default=180, help='Polling interval in seconds (default: 180)')
    parser.add_argument('--max-retries', type=int, default=5, help='Max download retries per image (default: 5)')
    parser.add_argument('--width', type=int, default=1920, help='Image width (default: 1920)')
    parser.add_argument('--height', type=int, default=1080, help='Image height (default: 1080)')
    parser.add_argument('--steps', type=int, default=20, help='Inference steps (default: 20)')
    parser.add_argument('--guidance', type=float, default=7.5, help='Guidance scale (default: 7.5)')
    parser.add_argument('--progress-file', default='replicate_progress.json', help='Progress save file')
    args = parser.parse_args()
    
    # Load API token
    token = load_api_token()
    print(f"[INFO] API token loaded: {token[:8]}...")
    
    # Load prompts
    prompts = load_prompts(args.prompts)
    print(f"[INFO] Loaded {len(prompts)} prompts from {args.prompts}")
    
    # Check for existing progress
    progress_path = Path(args.progress_file)
    if progress_path.exists():
        print(f"[INFO] Found existing progress file: {args.progress_file}")
        with open(progress_path, 'r', encoding='utf-8') as f:
            existing = json.load(f)
        # Filter out completed tasks
        prompts = [p for p in prompts if not any(t['filename'] == p['filename'] and t.get('downloaded') for t in existing)]
        print(f"[INFO] {len(prompts)} prompts remaining after filtering completed tasks")
    
    if not prompts:
        print("[INFO] All prompts already completed!")
        return
    
    # Process in batches
    all_results = []
    total = len(prompts)
    
    for i in range(0, total, args.batch_size):
        batch = prompts[i:i + args.batch_size]
        print(f"\n{'='*60}")
        print(f"BATCH {i//args.batch_size + 1}/{(total-1)//args.batch_size + 1} ({len(batch)} prompts)")
        print(f"{'='*60}")
        
        results = submit_batch(token, batch, args.width, args.height, args.steps, args.guidance)
        all_results.extend(results)
        
        # Save progress after each batch
        save_progress(all_results, args.progress_file)
        
        # Small delay between batches
        if i + args.batch_size < total:
            print(f"\n[PAUSE] Waiting 5s before next batch...")
            time.sleep(5)
    
    # Poll and download
    print(f"\n{'='*60}")
    print(f"ALL BATCHES SUBMITTED — Starting polling loop")
    print(f"{'='*60}")
    
    final_results = poll_and_download(
        token, all_results, args.output_dir,
        args.poll_interval, args.max_retries
    )
    
    # Save final progress
    save_progress(final_results, args.progress_file)
    
    # Print summary
    downloaded = sum(1 for t in final_results if t.get('downloaded'))
    failed = sum(1 for t in final_results if t['status'] == 'failed')
    print(f"\n{'='*60}")
    print(f"SUMMARY: {downloaded} downloaded, {failed} failed, {len(final_results) - downloaded - failed} other")
    print(f"Images saved to: {Path(args.output_dir).resolve()}")
    print(f"{'='*60}")


if __name__ == '__main__':
    main()
