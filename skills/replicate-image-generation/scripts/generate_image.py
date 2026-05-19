#!/usr/bin/env python3
"""
Replicate Image Generator — Single Image
Generates one image from a prompt using Google Nano Banana Pro.
Primary model for educational diagrams with clean readable text.
Fallback: Recraft v4.1

Usage:
    python generate_image.py --prompt "your prompt here" --output-dir "./images"
    python generate_image.py --model recraft-ai/recraft-v4.1 --prompt "your prompt" --output-dir "./images"
    python generate_image.py --help

Requires: REPLICATE_API_TOKEN in .env at project root.
"""
import os, sys, time, json, argparse
from pathlib import Path

# ── Safety Constants ────────────────────────────────────────────────
MAX_TOTAL_SECONDS = 600   # 10 min hard cap per image
POLL_INTERVAL = 10        # seconds between status checks

# ── Load API Token ──────────────────────────────────────────────────
def load_token():
    project_root = Path(__file__).resolve().parents[3]
    env_path = project_root / ".env"
    token = None
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("REPLICATE_API_TOKEN="):
                token = line.split("=", 1)[1].strip()
                break
    if not token:
        print("ERROR: REPLICATE_API_TOKEN not found in .env at project root.")
        sys.exit(1)
    return token

# ── Parse Args ─────────────────────────────────────────────────────
def parse_args():
    p = argparse.ArgumentParser(description="Replicate single image generator")
    p.add_argument("--prompt",      required=True, help="Image description prompt")
    p.add_argument("--output-dir", default="./images", help="Output directory")
    p.add_argument("--filename",   default=None, help="Output filename (auto-generated if omitted)")
    p.add_argument("--model",      default="google/nano-banana-pro",
                   help="Model ID (default: google/nano-banana-pro)")
    p.add_argument("--width",      type=int, default=1280)
    p.add_argument("--height",     type=int, default=960)
    p.add_argument("--format",     default="png", choices=["png", "webp"],
                   help="Output format (default: png)")
    p.add_argument("--dry-run",    action="store_true",
                   help="Print what would be done without making API calls")
    return p.parse_args()

# ── Main ────────────────────────────────────────────────────────────
def main():
    args = parse_args()

    if args.dry_run:
        print(f"[DRY RUN] Would generate 1 image:")
        print(f"  Model:   {args.model}")
        print(f"  Prompt:  {args.prompt[:80]}...")
        print(f"  Output:  {args.output_dir}/")
        print(f"  Format:  {args.format}")
        return

    token    = load_token()
    headers  = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    out_dir  = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    payload = {
        "input": {
            "prompt":       args.prompt,
            "width":        args.width,
            "height":       args.height,
            "output_format": args.format,
        }
    }

    # ── 1. Create prediction ────────────────────────────────────────
    print(f"[1/3] Submitting to {args.model}...")
    r = __import__("requests").post(
        f"https://api.replicate.com/v1/models/{args.model}/predictions",
        headers=headers, json=payload, timeout=30
    )
    if r.status_code != 201:
        print(f"ERROR: Failed to create prediction ({r.status_code}): {r.text[:300]}")
        sys.exit(1)

    pred_id  = r.json()["id"]
    endpoint = f"https://api.replicate.com/v1/predictions/{pred_id}"
    print(f"      Prediction ID: {pred_id}")

    # ── 2. Poll with wall-clock timer ────────────────────────────────
    start_time = time.time()
    while True:
        elapsed = time.time() - start_time
        if elapsed > MAX_TOTAL_SECONDS:
            print(f"ERROR: Hard cap reached ({MAX_TOTAL_SECONDS}s). Canceling prediction.")
            __import__("requests").post(
                f"https://api.replicate.com/v1/predictions/{pred_id}/cancel",
                headers=headers, timeout=15
            )
            sys.exit(1)

        r = __import__("requests").get(endpoint, headers=headers, timeout=30)
        data = r.json()
        status = data.get("status", "")
        remaining = int(MAX_TOTAL_SECONDS - elapsed)
        print(f"[2/3] Status: {status:12s}  ({remaining}s remaining)")

        if status == "succeeded":
            output = data.get("output")
            if not output:
                print("ERROR: No output URL in response.")
                sys.exit(1)
            if isinstance(output, list):
                output = output[0]
            print(f"      Output URL: {output[:80]}...")
            break
        elif status in ("failed", "canceled"):
            err = data.get("error", "Unknown error")
            print(f"ERROR: Prediction {status}: {err}")
            sys.exit(1)

        time.sleep(POLL_INTERVAL)

    # ── 3. Download ─────────────────────────────────────────────────
    print("[3/3] Downloading...")
    try:
        img_data = __import__("requests").get(output, timeout=60)
        img_data.raise_for_status()
    except Exception as e:
        print(f"ERROR: Download failed: {e}")
        sys.exit(1)

    ext  = args.format
    name = args.filename or f"generated_{int(time.time())}.{ext}"
    path = out_dir / name
    path.write_bytes(img_data.content)
    size_kb = path.stat().st_size / 1024
    print(f"      Saved: {path}  ({size_kb:.0f} KB)")

if __name__ == "__main__":
    main()
