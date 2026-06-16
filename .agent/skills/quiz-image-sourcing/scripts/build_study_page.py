#!/usr/bin/env python3
"""
build_study_page.py — Generate the interactive HTML study page from template + data.

Usage:
    python build_study_page.py [--config ../config.json]
                               [--data ../screenshots/all_movies.json]
                               [--template ../templates/study-page.html]
                               [--output ../screenshots/study.html]

Reads the HTML template, injects movie data as JSON, and writes the final study page.
The template must contain a {{MOVIES_JSON}} placeholder.

Requirements: Python 3.x (standard library only).
"""

import json
import os
import argparse


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def build_movies_json(config, data):
    """Build the JavaScript MOVIES object from config + downloaded image data."""
    movies_js = {}

    for movie in config["movies"]:
        key = movie["key"]
        dir_name = movie.get("dir_name", key)

        if key not in data:
            print(f"  WARNING: No image data for {movie['title']}, skipping")
            continue

        movie_data = data[key]
        images = movie_data.get("images", [])

        if not images:
            print(f"  WARNING: No images downloaded for {movie['title']}, skipping")
            continue

        # Build image entries (filename + dimensions only, paths are relative)
        img_entries = []
        for img in images:
            img_entries.append({
                "f": img["filename"],
                "w": img["width"],
                "h": img["height"]
            })

        movies_js[key] = {
            "title": movie["title"],
            "year": movie["year"],
            "note": movie.get("role_note", ""),
            "dir": dir_name,
            "images": img_entries
        }

    return movies_js


def main():
    parser = argparse.ArgumentParser(description="Build the HTML study page")
    parser.add_argument("--config", default=os.path.join("..", "config.json"),
                        help="Path to config.json")
    parser.add_argument("--data", default=os.path.join("..", "screenshots", "all_movies.json"),
                        help="Path to all_movies.json")
    parser.add_argument("--template", default=os.path.join("..", "templates", "study-page.html"),
                        help="Path to the HTML template")
    parser.add_argument("--output", default=os.path.join("..", "screenshots", "study.html"),
                        help="Path for the output HTML file")
    args = parser.parse_args()

    config = load_json(args.config)
    data = load_json(args.data)

    with open(args.template, "r", encoding="utf-8") as f:
        template_html = f.read()

    if "{{MOVIES_JSON}}" not in template_html:
        print("ERROR: Template is missing the {{MOVIES_JSON}} placeholder!")
        sys.exit(1)

    # Build the movies JSON
    movies_js = build_movies_json(config, data)
    movies_json_str = json.dumps(movies_js, indent=2, ensure_ascii=False)

    # Inject into template
    output_html = template_html.replace("{{MOVIES_JSON}}", movies_json_str)

    # Ensure output directory exists
    os.makedirs(os.path.dirname(args.output), exist_ok=True)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output_html)

    # Count stats
    total_movies = len(movies_js)
    total_images = sum(len(m["images"]) for m in movies_js.values())
    file_size_kb = os.path.getsize(args.output) / 1024

    print(f"Study page built successfully!")
    print(f"  Movies: {total_movies}")
    print(f"  Images: {total_images}")
    print(f"  File size: {file_size_kb:.1f} KB")
    print(f"  Output: {args.output}")


if __name__ == "__main__":
    import sys
    main()
