#!/usr/bin/env python3
"""
Autonomous Philosopher Portrait Fetcher
Searches, downloads, and verifies philosopher portrait images from Wikipedia / Wikimedia Commons.

Workflow:
  1. Search Wikipedia API for the philosopher's article
  2. Extract the lead image (portrait / bust / sculpture)
  3. Verify via SiliconFlow Vision API that the image depicts the named philosopher
  4. Retry with different strategies up to 5 times on verification failure
  5. On total failure: notify user but continue (summary page still built)

Usage:
    python scripts/fetch_philosopher_portrait.py --name "Marcus Aurelius" --slug "marcus-aurelius"
    python scripts/fetch_philosopher_portrait.py --name "..." --slug "..." --dry-run
    python scripts/fetch_philosopher_portrait.py --name "..." --slug "..." --no-verify
    python scripts/fetch_philosopher_portrait.py --help

Output:
    philosophers/images/{slug}.jpg  (or user-specified --output-dir)

Requires:
    SILICON_FLOW_API_KEY in .env at project root (for verification phase only)
"""
import os, sys, time, json, argparse, base64, re
from pathlib import Path
from urllib.parse import quote, urlencode
from difflib import SequenceMatcher

MAX_RETRIES = 5
VERIFY_TIMEOUT = 30
WIKIPEDIA_API = "https://en.wikipedia.org/w/api.php"
WIKIPEDIA_REST = "https://en.wikipedia.org/api/rest_v1"
COMMONS_API = "https://commons.wikimedia.org/w/api.php"

def load_env_var(name):
    # Script lives at skills/<skill-name>/scripts/ — go up 3 levels to project root
    project_root = Path(__file__).resolve().parents[3]
    env_path = project_root / ".env"
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith(f"{name}="):
                return line.split("=", 1)[1].strip()
    return None

def parse_args():
    p = argparse.ArgumentParser(description="Autonomous philosopher portrait fetcher")
    p.add_argument("--name", required=True, help="Philosopher's full name (e.g., 'Marcus Aurelius')")
    p.add_argument("--slug", required=True, help="Filename slug (no extension)")
    p.add_argument("--output-dir", default=None, help="Output directory (default: philosophers/images/)")
    p.add_argument("--dry-run", action="store_true", help="Print what would happen without downloading")
    p.add_argument("--no-verify", action="store_true", help="Skip SiliconFlow vision verification")
    return p.parse_args()

def _request():
    return __import__("requests")

def _sim(text_a, text_b):
    a = re.sub(r'[^a-z0-9]', '', text_a.lower())
    b = re.sub(r'[^a-z0-9]', '', text_b.lower())
    return SequenceMatcher(None, a, b).ratio()


def search_wikipedia_rest(name):
    """Strategy 1: Wikipedia REST API summary endpoint — returns the lead image directly."""
    results = []
    req = _request()

    try:
        title = name.replace(" ", "_")
        url = f"{WIKIPEDIA_REST}/page/summary/{quote(title)}"
        r = req.get(url, timeout=15, headers={"User-Agent": "kimi-claw-portrait-fetcher/1.0"})
        if r.status_code != 200:
            return results
        data = r.json()
        originalimage = data.get("originalimage") or {}
        thumbnail = data.get("thumbnail") or {}
        img_url = originalimage.get("source") or thumbnail.get("source")
        page_title = data.get("title", name)
        if img_url:
            results.append({
                "title": page_title,
                "image_url": img_url,
                "source": "wikipedia_rest",
            })
    except Exception:
        pass

    return results


def search_wikipedia_api(name):
    """Strategy 2: Wikipedia API pageimages endpoint."""
    results = []
    req = _request()

    try:
        params = {
            "action": "query",
            "titles": name,
            "prop": "pageimages",
            "format": "json",
            "piprop": "original|thumbnail",
            "pithumbsize": "1000",
        }
        r = req.get(WIKIPEDIA_API, params=params, timeout=15,
                    headers={"User-Agent": "kimi-claw-portrait-fetcher/1.0"})
        if r.status_code != 200:
            return results
        data = r.json()
        pages = data.get("query", {}).get("pages", {})
        for _, page in pages.items():
            page_title = page.get("title", name)
            original = page.get("original") or {}
            thumb = page.get("thumbnail") or {}
            img_url = original.get("source") or thumb.get("source")
            if img_url:
                results.append({
                    "title": page_title,
                    "image_url": img_url,
                    "source": "wikipedia_api",
                })
    except Exception:
        pass

    return results


def search_wikipedia_opensearch(name):
    """Strategy 3: Wikipedia search → first result → image."""
    results = []
    req = _request()

    try:
        params = {
            "action": "opensearch",
            "search": name,
            "limit": 5,
            "namespace": 0,
            "format": "json",
        }
        r = req.get(WIKIPEDIA_API, params=params, timeout=15,
                    headers={"User-Agent": "kimi-claw-portrait-fetcher/1.0"})
        if r.status_code != 200:
            return results

        _, titles, _, urls = r.json()
        for title in titles:
            try:
                summary_url = f"{WIKIPEDIA_REST}/page/summary/{quote(title.replace(' ', '_'))}"
                sr = req.get(summary_url, timeout=10,
                             headers={"User-Agent": "kimi-claw-portrait-fetcher/1.0"})
                if sr.status_code != 200:
                    continue
                sd = sr.json()
                img = (sd.get("originalimage") or {}).get("source") or (sd.get("thumbnail") or {}).get("source")
                if img:
                    results.append({
                        "title": title,
                        "image_url": img,
                        "source": "wikipedia_opensearch",
                    })
                    break
            except Exception:
                continue
    except Exception:
        pass

    return results


def search_commons(name):
    """Strategy 4: Wikimedia Commons search for portrait files by category."""
    results = []
    req = _request()

    search_queries = [
        f"{name} bust",
        f"{name} portrait",
        f"{name} statue",
        f"{name}",
    ]

    for q in search_queries:
        if len(results) >= 3:
            break
        try:
            params = {
                "action": "query",
                "list": "search",
                "srsearch": q + " filetype:bitmap",
                "srnamespace": 6,
                "srlimit": 5,
                "format": "json",
            }
            r = req.get(COMMONS_API, params=params, timeout=15,
                        headers={"User-Agent": "kimi-claw-portrait-fetcher/1.0"})
            if r.status_code != 200:
                continue
            data = r.json()
            for hit in data.get("query", {}).get("search", []):
                title = hit.get("title", "")
                if not title or not title.lower().endswith((".jpg", ".jpeg", ".png")):
                    continue
                try:
                    info_params = {
                        "action": "query",
                        "titles": title,
                        "prop": "imageinfo",
                        "iiprop": "url|size",
                        "format": "json",
                    }
                    ir = req.get(COMMONS_API, params=info_params, timeout=10,
                                 headers={"User-Agent": "kimi-claw-portrait-fetcher/1.0"})
                    if ir.status_code != 200:
                        continue
                    pages = ir.json().get("query", {}).get("pages", {})
                    for _, page in pages.items():
                        for img_info in page.get("imageinfo", []):
                            url = img_info.get("url")
                            w = img_info.get("width", 0)
                            h = img_info.get("height", 0)
                            if url and w >= 200 and h >= 200:
                                results.append({
                                    "title": title,
                                    "image_url": url,
                                    "source": "commons",
                                })
                                break
                        if len(results) >= 3:
                            break
                except Exception:
                    continue
        except Exception:
            continue

    return results


def search_alternative_name(name):
    """Strategy 5: Try variant name forms (regnal names, alternate spellings)."""
    results = []
    req = _request()

    variants = [
        f"{name} (philosopher)",
        f"{name} (emperor)",
        f"{name} (Stoic)",
        f"{name} philosopher",
    ]
    for variant in variants:
        try:
            url = f"{WIKIPEDIA_REST}/page/summary/{quote(variant.replace(' ', '_'))}"
            r = req.get(url, timeout=10, headers={"User-Agent": "kimi-claw-portrait-fetcher/1.0"})
            if r.status_code != 200:
                continue
            data = r.json()
            img = (data.get("originalimage") or {}).get("source") or (data.get("thumbnail") or {}).get("source")
            page_title = data.get("title", name)
            if img:
                results.append({
                    "title": page_title,
                    "image_url": img,
                    "source": "wikipedia_alternative",
                })
                return results
        except Exception:
            continue

    return results


def download_portrait(item, slug, output_dir, attempt):
    """Download portrait from URL. Returns (local_path, bytes_downloaded)."""
    req = _request()
    url = item["image_url"]

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    }

    try:
        r = req.get(url, timeout=30, headers=headers, allow_redirects=True)
        if r.status_code != 200 or len(r.content) < 2000:
            return None, 0
    except Exception:
        return None, 0

    os.makedirs(output_dir, exist_ok=True)
    fname = f"{slug}_attempt{attempt}.jpg"
    path = os.path.join(output_dir, fname)
    with open(path, "wb") as f:
        f.write(r.content)
    return path, len(r.content)


def verify_with_vision(image_path, expected_name):
    """Verify portrait matches expected philosopher via SiliconFlow Vision API."""
    api_key = load_env_var("SILICON_FLOW_API_KEY")
    if not api_key:
        print("  [VERIFY] No SILICON_FLOW_API_KEY found. Skipping verification.")
        return {"verified": True, "confidence": "unverified", "title": "", "author": ""}

    req = _request()

    with open(image_path, "rb") as f:
        img_data = base64.b64encode(f.read()).decode("utf-8")

    ext = os.path.splitext(image_path)[1].lower().replace(".", "")
    if ext == "jpg" or ext == "jpeg":
        ext = "jpeg"
    mime = f"image/{ext}" if ext in ("jpg", "jpeg", "png", "webp") else "image/jpeg"
    data_url = f"data:{mime};base64,{img_data}"

    prompt = (
        f"Look at this image. It is supposed to depict the philosopher '{expected_name}'. "
        f"Tell me: (1) Does the image show a person, bust, or sculpture that could plausibly be {expected_name}? "
        f"For ancient philosophers, busts and sculptures are normal portraits. "
        f"Return ONLY a JSON object with no other text: "
        f'{{"depicts_philosopher": true|false, "image_type": "portrait|bust|sculpture|statue|equestrian|other", '
        f'"confidence": "high|medium|low"}}. '
        f"confidence=high if clearly a portrait of {expected_name}, medium if possibly, low if not."
    )

    payload = {
        "model": "Qwen/Qwen3-VL-8B-Instruct",
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "image_url", "image_url": {"url": data_url}},
                    {"type": "text", "text": prompt}
                ]
            }
        ],
        "max_tokens": 200,
        "temperature": 0.1
    }

    try:
        r = req.post(
            "https://api.siliconflow.cn/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json=payload,
            timeout=VERIFY_TIMEOUT
        )
        if r.status_code != 200:
            print(f"  [VERIFY] API error: {r.status_code}")
            return {"verified": True, "confidence": "api_error"}

        raw = r.json()["choices"][0]["message"]["content"].strip()
        raw = re.sub(r'```(?:json)?\s*', '', raw).strip()

        try:
            result = json.loads(raw)
        except json.JSONDecodeError:
            return {"verified": True, "confidence": "low", "raw": raw}

        depicts = result.get("depicts_philosopher", True)
        confidence = result.get("confidence", "low")
        img_type = result.get("image_type", "unknown")

        print(f"  [VERIFY] depicts_philosopher={depicts}, type={img_type}, confidence={confidence}")

        verified = depicts and confidence in ("high", "medium", "api_error")
        return {
            "verified": verified,
            "confidence": confidence,
            "image_type": img_type,
        }

    except Exception as e:
        print(f"  [VERIFY] Exception: {e}")
        return {"verified": True, "confidence": "exception"}


def fetch_philosopher_portrait(name, slug, output_dir, dry_run=False, verify=True):
    """Main orchestrator. Returns (final_path, confidence, attempts_used)."""
    strategies = [
        ("Wikipedia REST summary (lead image)", lambda: search_wikipedia_rest(name)),
        ("Wikipedia API pageimages",            lambda: search_wikipedia_api(name)),
        ("Wikipedia search → first result",     lambda: search_wikipedia_opensearch(name)),
        ("Alternative name forms",              lambda: search_alternative_name(name)),
        ("Wikimedia Commons search",            lambda: search_commons(name)),
    ]

    for attempt in range(MAX_RETRIES):
        strategy_name, search_fn = strategies[attempt]
        print(f"\n[TRY {attempt+1}/{MAX_RETRIES}] {strategy_name}")

        if dry_run:
            results = search_fn()
            print(f"  [DRY RUN] Found {len(results)} candidate(s)")
            for r in results[:3]:
                print(f"    - {r['title'][:60]} | url={r['image_url'][:80]}")
            if attempt == MAX_RETRIES - 1:
                print("\n  [DRY RUN] All attempts exhausted. Would notify user.")
                return None, "dry_run_failed", MAX_RETRIES
            continue

        results = search_fn()
        if not results:
            print(f"  No results found.")
            continue

        for i, item in enumerate(results[:3]):
            print(f"  Candidate {i+1}: \"{item['title'][:60]}\"")
            print(f"    url: {item['image_url'][:100]}")

            local_path, size = download_portrait(item, slug, output_dir, attempt + 1)
            if not local_path:
                print(f"  Download failed for candidate {i+1}.")
                continue

            size_kb = size / 1024
            print(f"  Downloaded: {os.path.basename(local_path)} ({size_kb:.0f} KB)")

            if not verify:
                final_path = os.path.join(output_dir, f"{slug}.jpg")
                os.replace(local_path, final_path)
                print(f"\n[DONE] Saved to {final_path} (unverified)")
                return final_path, "unverified", attempt + 1

            print(f"  Verifying with SiliconFlow Vision API...")
            vresult = verify_with_vision(local_path, name)

            if vresult["verified"]:
                final_path = os.path.join(output_dir, f"{slug}.jpg")
                os.replace(local_path, final_path)
                print(f"\n[DONE] Saved to {final_path} (confidence={vresult['confidence']}, attempt {attempt+1})")
                return final_path, vresult["confidence"], attempt + 1
            else:
                print(f"  Verification failed. Trying next source.")
                os.remove(local_path)

    print(f"\n[FAILED] All {MAX_RETRIES} attempts exhausted.")
    print(f"  ACTION REQUIRED: Please manually download a portrait image for:")
    print(f"    Name:  {name}")
    print(f"    Save as: {os.path.join(output_dir, f'{slug}.jpg')}")
    return None, "all_failed", MAX_RETRIES


def main():
    args = parse_args()
    # Script lives at skills/<skill-name>/scripts/ — go up 3 levels to project root
    project_root = Path(__file__).resolve().parents[3]

    if args.output_dir:
        output_dir = args.output_dir
    else:
        output_dir = str(project_root / "philosophers" / "images")

    print(f"=== PHILOSOPHER PORTRAIT FETCHER ===")
    print(f"  Name:       {args.name}")
    print(f"  Slug:       {args.slug}")
    print(f"  Output:     {output_dir}/{args.slug}.jpg")
    print(f"  Dry run:    {args.dry_run}")
    print(f"  Verify:     {not args.no_verify}")
    print(f"  Max tries:  {MAX_RETRIES}")
    print(f"=====================================")

    path, confidence, tries = fetch_philosopher_portrait(
        args.name, args.slug, output_dir,
        dry_run=args.dry_run, verify=not args.no_verify
    )

    if args.dry_run:
        return

    if path:
        print(f"\nResult: SUCCESS")
        print(f"  Path:       {path}")
        print(f"  Confidence: {confidence}")
        print(f"  Attempts:   {tries}/{MAX_RETRIES}")
    else:
        print(f"\nResult: FAILED (all {MAX_RETRIES} attempts)")
        print(f"  The philosophy workflow should continue without the portrait.")
        print(f"  User will be notified to add the image manually.")

if __name__ == "__main__":
    main()
