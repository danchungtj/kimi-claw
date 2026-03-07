#!/usr/bin/env python3
"""
Patient WaveSpeed Generator v2 — TRUE one-at-a-time.
Submits ONE image, polls until DONE, downloads, THEN moves to next.
Uses DNS patch (IP 49.51.190.24) for China/GFW compatibility.
"""
import os, sys, json, time, argparse, urllib3, warnings
from pathlib import Path
from datetime import datetime

import requests
from dotenv import load_dotenv

load_dotenv()

# Suppress SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
warnings.filterwarnings('ignore', message='Unverified HTTPS request')

API_HOST = "api.wavespeed.ai"
BASE_URL = f"https://{API_HOST}"
MODEL = "google/nano-banana-pro/text-to-image"


def api_headers(api_key):
    return {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }


def submit_one(api_key, prompt, width=854, height=480):
    """Submit a single prompt. Returns prediction ID or None."""
    url = f"{BASE_URL}/api/v2/{MODEL}"
    payload = {
        "prompt": prompt,
        "size": f"{width}x{height}",
        "num_inference_steps": 20,
        "guidance_scale": 7.5,
    }

    try:
        r = requests.post(url, json=payload, headers=api_headers(api_key),
                          verify=False, timeout=180)
        r.raise_for_status()
        resp = r.json()

        # WaveSpeed wraps response in {"code", "message", "data": {...}}
        data = resp.get("data", resp)  # unwrap or use as-is

        pred_id = data.get("id")
        status = data.get("status", "unknown")
        outputs = data.get("outputs")
        poll_url = (data.get("urls") or {}).get("get", "")

        print(f"  Submit response: status={status}, id={pred_id}")

        # If already completed instantly
        if outputs and len(outputs) > 0 and outputs[0]:
            return {"done": True, "url": outputs[0], "id": pred_id}

        # Any other status with an ID means we should poll
        if pred_id:
            return {"done": False, "url": None, "id": pred_id, "poll_url": poll_url}

        # No ID, real failure
        print(f"  Unexpected response: {json.dumps(resp, indent=2)[:300]}")
        return None

    except Exception as e:
        print(f"  Submit error: {e}")
        return None


def poll_until_done(api_key, pred_id, poll_interval=30, max_polls=120, poll_url=None):
    """Poll prediction status until completed or failed. VERY patient."""
    # Use the poll URL from submit response, falling back to /result endpoint
    if poll_url:
        status_url = poll_url.replace(f"https://{API_HOST}", BASE_URL)
    else:
        status_url = f"{BASE_URL}/api/v2/predictions/{pred_id}/result"

    for attempt in range(1, max_polls + 1):
        try:
            r = requests.get(status_url, headers=api_headers(api_key),
                             verify=False, timeout=180)
            r.raise_for_status()
            resp = r.json()

            # Unwrap {"code", "message", "data": {...}} wrapper
            data = resp.get("data", resp)

            status = data.get("status", "unknown")
            outputs = data.get("outputs") or data.get("output")

            if status in ("completed", "succeeded"):
                if outputs:
                    out_url = outputs[0] if isinstance(outputs, list) else outputs
                    return out_url
                else:
                    print(f"  Poll {attempt}: completed but no output URL yet, waiting...")

            elif status in ("failed", "error"):
                err = data.get("error", "unknown error")
                print(f"  FAILED: {err}")
                return None

            else:
                # "created", "processing", "queued", "starting", etc - keep waiting
                mins = (attempt * poll_interval) / 60
                print(f"  Poll {attempt}/{max_polls}: {status} ({mins:.1f}min elapsed)")

        except Exception as e:
            print(f"  Poll {attempt}: connection error: {e}")

        time.sleep(poll_interval)

    print(f"  Gave up after {max_polls * poll_interval / 60:.0f} minutes")
    return None


def download_image(image_url, output_path):
    """Download image, applying DNS patch if needed."""
    try:
        dl_url = image_url
        dl_headers = {}
        if API_HOST in dl_url:
            dl_url = dl_url.replace(f"https://{API_HOST}", BASE_URL)
            dl_headers = {"Host": API_HOST}

        r = requests.get(dl_url, headers=dl_headers, verify=False, timeout=300)
        r.raise_for_status()

        with open(output_path, 'wb') as f:
            f.write(r.content)

        return len(r.content) / 1024
    except Exception as e:
        print(f"  Download error: {e}")
        return None


def main():
    parser = argparse.ArgumentParser(description="Patient WaveSpeed v2 (truly 1 at a time)")
    parser.add_argument("--prompts", required=True)
    parser.add_argument("--output-dir", default="./images")
    parser.add_argument("--width", type=int, default=854)
    parser.add_argument("--height", type=int, default=480)
    parser.add_argument("--poll-interval", type=int, default=30)
    parser.add_argument("--max-polls", type=int, default=120)
    parser.add_argument("--start-index", type=int, default=0)
    parser.add_argument("--count", type=int, default=1, help="How many images to generate this run")
    parser.add_argument("--progress-file", default="wavespeed_progress.json")
    args = parser.parse_args()

    api_key = os.getenv("WAVESPEED_API_KEY")
    if not api_key:
        print("[ERROR] Set WAVESPEED_API_KEY env var")
        sys.exit(1)

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(args.prompts, 'r', encoding='utf-8') as f:
        prompts = json.load(f)

    # Load progress
    progress = {}
    progress_path = Path(args.progress_file)
    if progress_path.exists():
        with open(progress_path, 'r') as f:
            progress = json.load(f)

    print(f"Loaded {len(prompts)} prompts, resolution {args.width}x{args.height}")
    print(f"Will generate {args.count} image(s) starting from index {args.start_index}")
    print(f"Poll: every {args.poll_interval}s, max {args.max_polls} attempts")
    print()

    generated = 0

    for i, item in enumerate(prompts):
        if i < args.start_index:
            continue
        if generated >= args.count:
            break

        filename = item['filename']
        prompt = item['prompt']
        output_file = output_dir / filename

        # Skip if already done
        if output_file.exists() and output_file.stat().st_size > 1000:
            print(f"[{i+1}/68] SKIP {filename} (exists)")
            continue
        if filename in progress and progress[filename].get('downloaded'):
            print(f"[{i+1}/68] SKIP {filename} (in progress file)")
            continue

        print(f"{'='*50}")
        print(f"[{i+1}/68] {filename}")
        print(f"  {prompt[:90]}...")
        print(f"{'='*50}")

        # STEP 1: Submit ONE prompt
        result = submit_one(api_key, prompt, args.width, args.height)
        if not result:
            print(f"  FAILED to submit. Stopping.")
            progress[filename] = {"status": "submit_failed", "downloaded": False}
            break

        # STEP 2: If not instantly done, POLL until done
        image_url = None
        if result["done"]:
            image_url = result["url"]
            print(f"  Completed instantly!")
        else:
            print(f"  Queued. Polling patiently...")
            image_url = poll_until_done(api_key, result["id"],
                                        args.poll_interval, args.max_polls,
                                        poll_url=result.get("poll_url"))

        # STEP 3: Download
        if image_url:
            print(f"  Downloading...")
            size_kb = download_image(image_url, output_file)
            if size_kb:
                print(f"  SUCCESS: {filename} ({size_kb:.0f} KB)")
                generated += 1
                progress[filename] = {
                    "status": "completed", "downloaded": True,
                    "size_kb": round(size_kb, 1),
                    "timestamp": datetime.now().isoformat()
                }
            else:
                print(f"  Download failed")
                progress[filename] = {"status": "download_failed", "downloaded": False}
        else:
            print(f"  No image URL. Generation may have failed.")
            progress[filename] = {"status": "generation_failed", "downloaded": False}

        # Save progress
        with open(progress_path, 'w') as f:
            json.dump(progress, f, indent=2)

    print(f"\nDone. Generated {generated} image(s).")


if __name__ == "__main__":
    main()
