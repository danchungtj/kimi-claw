#!/usr/bin/env python3
"""
download_stills.py — Download still frame images from IMDb for all movies in config.json.

Usage:
    python download_stills.py [--config ../config.json] [--output ../screenshots] [--count 10]

Reads the movie list from config.json, fetches image metadata from the IMDb API,
and downloads the top N still_frame images per movie (sorted by resolution).

Images are saved to screenshots/{movie_key}/{movie_key}_{NN}_{WxH}.jpg
Metadata is saved to screenshots/all_movies.json.

Requirements: Python 3.x + curl on PATH (no pip installs needed).
"""

import json
import os
import sys
import subprocess
import time
import argparse


def load_config(config_path):
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)


def fetch_movie_images(imdb_id, api_base, page_size=50):
    """Fetch image metadata for a single movie from the IMDb API."""
    url = f"{api_base}/titles/{imdb_id}/images?pageSize={page_size}"
    result = subprocess.run(
        ["curl", "-s", "-H", "User-Agent: curl/8.0", url],
        capture_output=True, text=True, timeout=30
    )
    if result.returncode != 0:
        raise RuntimeError(f"curl failed with code {result.returncode}")
    return json.loads(result.stdout)


def download_image(url, filepath, timeout=45):
    """Download a single image using curl."""
    result = subprocess.run(
        ["curl", "-s", "-o", filepath, "-L",
         "-H", "User-Agent: curl/8.0",
         "--connect-timeout", "15",
         "--max-time", str(timeout),
         url],
        timeout=timeout + 5
    )
    # Verify download succeeded (file exists and is > 1KB)
    return os.path.exists(filepath) and os.path.getsize(filepath) > 1000


def main():
    parser = argparse.ArgumentParser(description="Download still frame images from IMDb")
    parser.add_argument("--config", default=os.path.join("..", "config.json"),
                        help="Path to config.json")
    parser.add_argument("--output", default=os.path.join("..", "screenshots"),
                        help="Path to screenshots directory")
    parser.add_argument("--count", type=int, default=10,
                        help="Number of stills to download per movie (default: 10)")
    args = parser.parse_args()

    config = load_config(args.config)
    api_base = config.get("api_base_url", "https://api.imdbapi.dev")
    page_size = config.get("image_page_size", 50)
    stills_per_movie = args.count
    movies = config["movies"]

    all_movies_data = {}

    for movie in movies:
        key = movie["key"]
        title = movie["title"]
        imdb_id = movie["imdb_id"]
        dir_name = movie.get("dir_name", key)
        movie_dir = os.path.join(args.output, dir_name)
        os.makedirs(movie_dir, exist_ok=True)

        # Fetch image metadata
        print(f"Fetching images for: {title}...")
        try:
            data = fetch_movie_images(imdb_id, api_base, page_size)
        except Exception as e:
            print(f"  ERROR fetching: {e}")
            all_movies_data[key] = {"title": title, "error": str(e), "images": []}
            continue

        # Filter and sort stills
        stills = [img for img in data.get("images", []) if img.get("type") == "still_frame"]
        stills.sort(key=lambda x: x.get("width", 0) * x.get("height", 0), reverse=True)
        stills_to_download = stills[:stills_per_movie]

        print(f"  Found {len(stills)} stills, downloading top {len(stills_to_download)}...")

        downloaded = []
        for i, img in enumerate(stills_to_download):
            img_url = img["url"]
            w = img.get("width", 0)
            h = img.get("height", 0)
            filename = f"{key}_{i+1:02d}_{w}x{h}.jpg"
            filepath = os.path.join(movie_dir, filename)

            # Skip if already downloaded
            if os.path.exists(filepath) and os.path.getsize(filepath) > 1000:
                downloaded.append({
                    "filename": filename,
                    "url": img_url,
                    "width": w,
                    "height": h,
                    "local_path": filepath
                })
                print(f"    [{i+1}/{len(stills_to_download)}] Already exists: {filename}")
                continue

            try:
                success = download_image(img_url, filepath)
                if success:
                    downloaded.append({
                        "filename": filename,
                        "url": img_url,
                        "width": w,
                        "height": h,
                        "local_path": filepath
                    })
                    print(f"    [{i+1}/{len(stills_to_download)}] Downloaded: {filename}")
                else:
                    print(f"    [{i+1}/{len(stills_to_download)}] FAILED (too small): {filename}")
            except Exception as e:
                print(f"    [{i+1}/{len(stills_to_download)}] ERROR: {e}")

            time.sleep(0.3)

        all_movies_data[key] = {
            "title": title,
            "imdb_id": imdb_id,
            "year": movie["year"],
            "role_note": movie.get("role_note", ""),
            "total_available_stills": len(stills),
            "downloaded": len(downloaded),
            "images": downloaded
        }
        print(f"  Done: {len(downloaded)}/{len(stills_to_download)} downloaded for {title}\n")
        time.sleep(0.5)

    # Save master metadata
    meta_path = os.path.join(args.output, "all_movies.json")
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(all_movies_data, f, indent=2, ensure_ascii=False)

    # Print summary
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    total_downloaded = 0
    for key, info in all_movies_data.items():
        count = info.get("downloaded", 0)
        total_downloaded += count
        status = f"{count} images" if info.get("images") else "ERROR"
        print(f"  {info['title']}: {status}")
    print(f"\nTotal: {total_downloaded} images downloaded")
    print(f"Metadata saved to: {meta_path}")


if __name__ == "__main__":
    main()
