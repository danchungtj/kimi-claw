#!/usr/bin/env python3
"""
Replicate Batch Image Generator
Generates multiple images from a JSON prompt file.
Process ONE PROMPT PER PREDICTION — no parallel submission.

Usage:
    python batch_generate.py --prompts prompts.json --output-dir "./images"
    python batch_generate.py --prompts prompts.json --output-dir "./images" --dry-run
    python batch_generate.py --help

Prompts JSON format:
{
  "model": "google/nano-banana-pro",       -- model (optional, default: nano-banana-pro)
  "format": "png",                          -- output format (optional, default: png)
  "width": 1280,                           -- width (optional)
  "height": 960,                            -- height (optional)
  "prompts": [
    { "name": "diagram-1", "prompt": "educational flowchart..." },
    { "name": "diagram-2", "prompt": "labeled diagram..." }
  ]
}

Requires: REPLICATE_API_TOKEN in .env at project root.
"""
import os, sys, time, json, argparse
from pathlib import Path

# ── Safety Constants ─────────────────────────────────────────────────
MAX_IMAGES_PER_RUN  = 10    # HARD CAP — never generate more than this per session
MAX_TOTAL_SECONDS   = 600   # 10 min total hard cap for entire batch
POLL_INTERVAL       = 10     # seconds between status checks
SCRIPT_DIR         = Path(__file__).resolve().parents[1]

# ── Load API Token ──────────────────────────────────────────────────
def load_token():
    project_root = SCRIPT_DIR.parents[1]
    env_path = project_root / ".env"
    token = None
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("REPLICATE_API_TOKEN="):
                token = line.split("=", 1)[1].strip()
                break
    if not token:
        print("ERROR: REPLICATE_API_TOKEN not found in .env")
        sys.exit(1)
    return token

# ── Parse Args ─────────────────────────────────────────────────────
def parse_args():
    p = argparse.ArgumentParser(description="Replicate batch image generator")
    p.add_argument("--prompts",    required=True, help="JSON file with prompts array")
    p.add_argument("--output-dir", default="./images",  help="Output directory")
    p.add_argument("--dry-run",    action="store_true",
                   help="Print what would be done without making API calls")
    return p.parse_args()

# ── Load Prompts JSON ───────────────────────────────────────────────
def load_prompts(path):
    if not Path(path).exists():
        print(f"ERROR: Prompts file not found: {path}")
        sys.exit(1)
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    prompts = data.get("prompts", [])
    if not prompts:
        print("ERROR: No prompts found in JSON file.")
        sys.exit(1)
    return data, prompts

# ── Submit & Poll One Prediction ────────────────────────────────────
def generate_one(headers, model, payload, filename, out_dir, max_seconds, poll_interval):
    start = time.time()
    req = __import__("requests")

    # Submit
    r = req.post(
        f"https://api.replicate.com/v1/models/{model}/predictions",
        headers=headers, json=payload, timeout=30
    )
    if r.status_code != 201:
        print(f"  ERROR: {r.status_code} — {r.text[:200]}")
        return False, 0

    pred_id  = r.json()["id"]
    endpoint = f"https://api.replicate.com/v1/predictions/{pred_id}"

    # Poll
    while True:
        elapsed = time.time() - start
        if elapsed > max_seconds:
            print(f"  HARD CAP REACHED ({max_seconds}s). Canceling.")
            req.post(f"{endpoint}/cancel", headers=headers, timeout=15)
            return False, elapsed
        if elapsed > max_seconds:
            return False, elapsed

        r = req.get(endpoint, headers=headers, timeout=30)
        status = r.json().get("status", "")
        rem = int(max_seconds - elapsed)
        print(f"  [{filename}] {status:12s}  ({rem}s left)")

        if status == "succeeded":
            output = r.json().get("output")
            if not output:
                print(f"  ERROR: No output URL")
                return False, elapsed
            if isinstance(output, list):
                output = output[0]
            img = req.get(output, timeout=60)
            img.raise_for_status()
            path = out_dir / filename
            path.write_bytes(img.content)
            sz = path.stat().st_size / 1024
            print(f"  [{filename}] SAVED ({sz:.0f} KB) in {elapsed:.0f}s")
            return True, elapsed
        elif status in ("failed", "canceled"):
            print(f"  ERROR: {status} — {r.json().get('error','')}")
            return False, elapsed

        time.sleep(poll_interval)

# ── Main ────────────────────────────────────────────────────────────
def main():
    args  = parse_args()
    data, prompts = load_prompts(args.prompts)

    # ── SAFETY: Cap at MAX_IMAGES ─────────────────────────────────
    total_prompts = len(prompts)
    if total_prompts > MAX_IMAGES_PER_RUN:
        print(f"WARNING: {total_prompts} prompts in file.")
        print(f"HARD CAP: Only generating first {MAX_IMAGES_PER_RUN}.")
        print(f"To generate more, split into separate runs.")
        prompts = prompts[:MAX_IMAGES_PER_RUN]

    model   = data.get("model",   "google/nano-banana-pro")
    fmt     = data.get("format",  "png")
    width   = data.get("width",   1280)
    height  = data.get("height",  960)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"=== REPLICATE BATCH GENERATOR ===")
    print(f"  Model:      {model}")
    print(f"  Prompts:    {len(prompts)}  (MAX={MAX_IMAGES_PER_RUN})")
    print(f"  Format:     {fmt}")
    print(f"  Size:       {width}x{height}")
    print(f"  Output:     {out_dir}")
    print(f"  Time cap:   {MAX_TOTAL_SECONDS}s total")
    print(f"  Per-image:  {MAX_TOTAL_SECONDS // len(prompts)}s max each")
    print(f"====================================")

    if args.dry_run:
        for p in prompts:
            print(f"[DRY RUN] Would generate: {p.get('name','unnamed')}")
            print(f"           {p.get('prompt','')[:80]}...")
        return

    token   = load_token()
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

    batch_start = time.time()
    ok, fail = 0, 0
    time_budget_per_image = MAX_TOTAL_SECONDS // len(prompts)

    for i, p in enumerate(prompts):
        elapsed_total = time.time() - batch_start

        # Check global time budget
        if elapsed_total >= MAX_TOTAL_SECONDS:
            print(f"\nGLOBAL TIME CAP ({MAX_TOTAL_SECONDS}s) reached. Stopping.")
            break

        print(f"\n[{i+1}/{len(prompts)}] {p.get('name','prompt')}")
        name    = f"{p.get('name', f'img_{i+1}')}.{fmt}"
        payload = {
            "input": {
                "prompt":        p["prompt"],
                "width":         width,
                "height":        height,
                "output_format": fmt,
            }
        }

        success, _ = generate_one(
            headers, model, payload, name, out_dir,
            max_seconds=time_budget_per_image,
            poll_interval=POLL_INTERVAL
        )
        if success:
            ok += 1
        else:
            fail += 1

    total_time = time.time() - batch_start
    print(f"\n====================================")
    print(f"Done in {total_time:.0f}s")
    print(f"  OK:     {ok}")
    print(f"  Failed: {fail}")
    print(f"  Total:  {ok + fail}/{len(prompts)}")

if __name__ == "__main__":
    main()
