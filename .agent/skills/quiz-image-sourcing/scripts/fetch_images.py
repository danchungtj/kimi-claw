#!/usr/bin/env python3
"""
fetch_images.py — Fetch image metadata from the IMDb API for all movies in config.json.

Usage:
    python fetch_images.py [--config ../config.json] [--output ../screenshots]

Reads the movie list from config.json, queries the IMDb API for each movie's images,
filters to still_frame type only, sorts by resolution, and saves metadata to
screenshots/movie_images_meta.json.

This script does NOT download images — use download_stills.py for that.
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
    data = json.loads(result.stdout)
    return data


def main():
    parser = argparse.ArgumentParser(description="Fetch image metadata from IMDb API")
    parser.add_argument("--config", default=os.path.join("..", "config.json"),
                        help="Path to config.json")
    parser.add_argument("--output", default=os.path.join("..", "screenshots"),
                        help="Path to screenshots directory")
    args = parser.parse_args()

    config = load_config(args.config)
    api_base = config.get("api_base_url", "https://api.imdbapi.dev")
    page_size = config.get("image_page_size", 50)
    movies = config["movies"]

    os.makedirs(args.output, exist_ok=True)

    results = {}
    for movie in movies:
        key = movie["key"]
        title = movie["title"]
        imdb_id = movie["imdb_id"]

        print(f"Fetching images for: {title} ({imdb_id})...")
        try:
            data = fetch_movie_images(imdb_id, api_base, page_size)
            all_images = data.get("images", [])
            stills = [img for img in all_images if img.get("type") == "still_frame"]
            stills.sort(key=lambda x: x.get("width", 0) * x.get("height", 0), reverse=True)

            results[key] = {
                "title": title,
                "imdb_id": imdb_id,
                "year": movie["year"],
                "role_note": movie.get("role_note", ""),
                "total_images": data.get("totalCount", 0),
                "stills_available": len(stills),
                "top_stills": stills[:15]  # Save top 15 for selection flexibility
            }
            print(f"  OK: {len(stills)} stills of {data.get('totalCount', 0)} total images")

        except Exception as e:
            results[key] = {"title": title, "error": str(e), "top_stills": []}
            print(f"  ERROR: {e}")

        time.sleep(0.5)  # Rate limiting courtesy

    # Save metadata
    meta_path = os.path.join(args.output, "movie_images_meta.json")
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\nMetadata saved to: {meta_path}")
    print(f"Movies processed: {len(results)}")
    errors = [k for k, v in results.items() if "error" in v]
    if errors:
        print(f"Errors: {', '.join(errors)}")


if __name__ == "__main__":
    main()
