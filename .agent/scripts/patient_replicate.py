#!/usr/bin/env python3
"""
Patient Replicate Generator — ONE image at a time.
Uses Replicate API with google/nano-banana-pro model.
Reads prompts from wavespeed-prompts.json, tracks progress in wavespeed_progress.json.
"""
import os, sys, json, time, argparse
from pathlib import Path
from datetime import datetime

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

import replicate


def generate_one(prompt, model, aspect_ratio="16:9", output_format="png"):
    """Generate a single image via Replicate using async prediction + polling."""
    try:
        client = replicate.Client(api_token=os.getenv("REPLICATE_API_TOKEN"))
        
        # Create prediction (non-blocking)
        ref = client.models.get(model)
        version = ref.latest_version
        
        prediction = client.predictions.create(
            model=model,
            input={
                "prompt": prompt,
                "aspect_ratio": aspect_ratio,
                "output_format": output_format,
            }
        )
        
        # Poll until done (up to 5 minutes)
        max_wait = 300
        elapsed = 0
        poll_interval = 5
        
        while prediction.status not in ("succeeded", "failed", "canceled"):
            time.sleep(poll_interval)
            elapsed += poll_interval
            prediction.reload()
            print(f"    ...polling ({elapsed}s, status: {prediction.status})", end="\r")
            if elapsed >= max_wait:
                print(f"\n  Timed out after {max_wait}s")
                return None
        
        print()  # newline after polling
        
        if prediction.status == "succeeded":
            return prediction.output
        else:
            print(f"  Prediction {prediction.status}: {prediction.error}")
            return None
            
    except Exception as e:
        print(f"  Replicate error: {e}")
        return None


def save_output(output, output_path):
    """Save Replicate output to disk. Handles URLs, FileOutput, and lists."""
    try:
        import urllib.request
        
        # Handle list output (some models return [url])
        if isinstance(output, list):
            output = output[0] if output else None
        
        if output is None:
            print("  No output to save")
            return None
        
        # Handle URL string (from predictions API)
        if isinstance(output, str) and output.startswith("http"):
            urllib.request.urlretrieve(output, output_path)
            size_kb = os.path.getsize(output_path) / 1024
            return size_kb
        
        # Handle FileOutput object (from replicate.run)
        if hasattr(output, 'read'):
            data = output.read()
            with open(output_path, 'wb') as f:
                f.write(data)
            size_kb = len(data) / 1024
            return size_kb
        
        print(f"  Unknown output type: {type(output)}")
        return None
    except Exception as e:
        print(f"  Save error: {e}")
        return None


def main():
    parser = argparse.ArgumentParser(description="Patient Replicate image generator (1 at a time)")
    parser.add_argument("--prompts", required=True, help="Path to wavespeed-prompts.json")
    parser.add_argument("--output-dir", default="./images", help="Where to save images")
    parser.add_argument("--start-index", type=int, default=0, help="Prompt index to start from")
    parser.add_argument("--count", type=int, default=1, help="How many images to generate this run")
    parser.add_argument("--progress-file", default="wavespeed_progress.json", help="Progress tracker")
    parser.add_argument("--aspect-ratio", default="16:9", help="Aspect ratio (default 16:9)")
    parser.add_argument("--model", default="ideogram-ai/ideogram-v2-turbo", help="Replicate model to use")
    args = parser.parse_args()

    # Check auth
    api_token = os.getenv("REPLICATE_API_TOKEN")
    if not api_token:
        print("[ERROR] Set REPLICATE_API_TOKEN in .env or environment")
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

    print(f"Loaded {len(prompts)} prompts")
    print(f"Will generate {args.count} image(s) starting from index {args.start_index}")
    print(f"Aspect ratio: {args.aspect_ratio}")
    print(f"Model: {args.model}")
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
        if filename in progress and progress[filename].get('downloaded'):
            print(f"[{i+1}/{len(prompts)}] SKIP {filename} (already done)")
            continue
        if output_file.exists() and output_file.stat().st_size > 1000:
            print(f"[{i+1}/{len(prompts)}] SKIP {filename} (file exists)")
            continue

        print(f"{'='*60}")
        print(f"[{i+1}/{len(prompts)}] {filename}")
        print(f"  Prompt: {prompt[:100]}...")
        print(f"{'='*60}")

        # Generate
        print(f"  Submitting to Replicate ({args.model.split('/')[-1]})...")
        start_time = time.time()
        output = generate_one(prompt, args.model, args.aspect_ratio)
        elapsed = time.time() - start_time

        if output is None:
            print(f"  FAILED after {elapsed:.1f}s — STOPPING (will not try next prompt)")
            progress[filename] = {
                "status": "failed",
                "downloaded": False,
                "source": "replicate",
                "timestamp": datetime.now().isoformat()
            }
            with open(progress_path, 'w') as f:
                json.dump(progress, f, indent=2)
            break

        # Save
        print(f"  Generated in {elapsed:.1f}s. Saving...")
        size_kb = save_output(output, output_file)

        if size_kb:
            print(f"  ✅ SUCCESS: {filename} ({size_kb:.0f} KB)")
            generated += 1
            progress[filename] = {
                "status": "completed",
                "downloaded": True,
                "integrated": False,
                "size_kb": round(size_kb, 1),
                "source": "replicate",
                "timestamp": datetime.now().isoformat()
            }
        else:
            print(f"  ❌ Save failed")
            progress[filename] = {
                "status": "save_failed",
                "downloaded": False,
                "source": "replicate",
                "timestamp": datetime.now().isoformat()
            }

        # Save progress after each image
        with open(progress_path, 'w') as f:
            json.dump(progress, f, indent=2)

        # Pause between images if generating more than one
        if generated < args.count:
            print(f"  Pausing 3s before next...")
            time.sleep(3)

    print(f"\nDone. Generated {generated}/{args.count} image(s).")


if __name__ == "__main__":
    main()
