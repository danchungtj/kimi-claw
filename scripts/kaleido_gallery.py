#!/usr/bin/env python3
"""
Kaleido Ink Gallery Manager
Manages the art gallery at class-ideas/gallery.html.

Usage:
    python scripts/kaleido_gallery.py add --png "file1.png" "file2.png"
    python scripts/kaleido_gallery.py remove --num 31
    python scripts/kaleido_gallery.py renumber --from 31
    python scripts/kaleido_gallery.py update-count --count 72
    python scripts/kaleido_gallery.py verify
    python scripts/kaleido_gallery.py --help

Subcommands:
    add          Convert PNG(s) to WebP, create thumbnails, delete PNGs.
                 Numbers are assigned sequentially after the last existing image.
    remove       Delete a specific image number (full + thumbnail).
    renumber     Close a gap by shifting all numbers after --from down by 1.
    update-count Update the COUNT value in gallery.html.
    verify       Check gallery integrity (no gaps, no missing thumbs, no stray PNGs).
"""
import argparse
import os
import re
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("ERROR: Pillow is required. Install with: pip install Pillow")
    sys.exit(1)

# Paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "class-ideas" / "images"
THUMBS_DIR = IMAGES_DIR / "thumbs"
GALLERY_HTML = PROJECT_ROOT / "class-ideas" / "gallery.html"

# Image specs
FULL_SIZE = (1920, 1080)
THUMB_SIZE = (480, 270)
WEBP_QUALITY = 85
THUMB_QUALITY = 80


def pad(n):
    return f"{n:02d}"


def get_highest_number():
    """Find the highest numbered kaleido-ink image."""
    nums = []
    for f in IMAGES_DIR.glob("kaleido-ink-*.webp"):
        match = re.search(r"kaleido-ink-(\d+)\.webp", f.name)
        if match:
            nums.append(int(match.group(1)))
    return max(nums) if nums else 0


def get_all_numbers():
    """Get sorted list of all image numbers."""
    nums = []
    for f in IMAGES_DIR.glob("kaleido-ink-*.webp"):
        match = re.search(r"kaleido-ink-(\d+)\.webp", f.name)
        if match:
            nums.append(int(match.group(1)))
    return sorted(nums)


def convert_png_to_webp(png_path, num):
    """Convert a PNG to WebP full-size + thumbnail. Delete PNG after."""
    img = Image.open(png_path)
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")

    name = f"kaleido-ink-{pad(num)}.webp"

    # Full-size WebP
    out_path = IMAGES_DIR / name
    img.save(str(out_path), "WEBP", quality=WEBP_QUALITY)
    size_kb = out_path.stat().st_size / 1024
    print(f"  Created {name} ({img.size[0]}x{img.size[1]}, {size_kb:.0f}KB)")

    # Thumbnail
    thumb_img = img.resize(THUMB_SIZE, Image.LANCZOS)
    thumb_path = THUMBS_DIR / name
    thumb_img.save(str(thumb_path), "WEBP", quality=THUMB_QUALITY)
    thumb_kb = thumb_path.stat().st_size / 1024
    print(f"  Created thumb {name} ({thumb_kb:.0f}KB)")

    # Delete original PNG
    png_path.unlink()
    print(f"  Deleted {png_path.name}")


def cmd_add(args):
    """Add new PNG images to the gallery."""
    THUMBS_DIR.mkdir(parents=True, exist_ok=True)
    next_num = get_highest_number() + 1

    for png_str in args.png:
        png_path = Path(png_str)
        if not png_path.is_absolute():
            png_path = IMAGES_DIR / png_path

        if not png_path.exists():
            print(f"ERROR: {png_path} not found")
            sys.exit(1)

        print(f"Adding {png_path.name} as #{next_num}...")
        convert_png_to_webp(png_path, next_num)
        next_num += 1

    total = get_highest_number()
    print(f"\nDone! Gallery now has {total} images.")
    print(f"Run: python scripts/kaleido_gallery.py update-count --count {total}")


def cmd_remove(args):
    """Remove an image by number."""
    num = args.num
    name = f"kaleido-ink-{pad(num)}.webp"

    main_path = IMAGES_DIR / name
    thumb_path = THUMBS_DIR / name

    deleted = False
    if main_path.exists():
        main_path.unlink()
        print(f"Deleted {main_path}")
        deleted = True
    if thumb_path.exists():
        thumb_path.unlink()
        print(f"Deleted {thumb_path}")
        deleted = True

    if not deleted:
        print(f"WARNING: No files found for #{num}")

    print(f"\nRun renumber to close the gap: python scripts/kaleido_gallery.py renumber --from {num}")


def cmd_renumber(args):
    """Renumber images to close a gap starting at --from."""
    start = args.from_num
    all_nums = get_all_numbers()

    if start not in all_nums:
        # Maybe already removed — check if gap exists
        higher = [n for n in all_nums if n > start]
        if not higher:
            print(f"No images numbered above {start}. Nothing to renumber.")
            return
        print(f"#{start} already gone. Renumbering from {start + 1}...")

    print(f"Renumbering: shifting everything after #{start} down by 1...\n")

    # Get numbers to shift (ascending order = safe, no collisions)
    to_shift = sorted([n for n in all_nums if n > start])

    for old_num in to_shift:
        new_num = old_num - 1
        old_name = f"kaleido-ink-{pad(old_num)}.webp"
        new_name = f"kaleido-ink-{pad(new_num)}.webp"

        # Main images
        old_path = IMAGES_DIR / old_name
        new_path = IMAGES_DIR / new_name
        if old_path.exists():
            os.replace(str(old_path), str(new_path))
            print(f"  images: {old_name} -> {new_name}")

        # Thumbnails
        old_thumb = THUMBS_DIR / old_name
        new_thumb = THUMBS_DIR / new_name
        if old_thumb.exists():
            os.replace(str(old_thumb), str(new_thumb))
            print(f"  thumbs: {old_name} -> {new_name}")

    total = get_highest_number()
    print(f"\nDone! Gallery now has {total} images.")
    print(f"Run: python scripts/kaleido_gallery.py update-count --count {total}")


def cmd_update_count(args):
    """Update COUNT in gallery.html."""
    count = args.count

    if not GALLERY_HTML.exists():
        print(f"ERROR: {GALLERY_HTML} not found")
        sys.exit(1)

    content = GALLERY_HTML.read_text(encoding="utf-8")
    original = content

    # Update const COUNT = NN
    content = re.sub(r"const\s+COUNT\s*=\s*\d+", f"const COUNT = {count}", content)
    # Update <p class="count">NN pieces</p>
    content = re.sub(r'(<p class="count">)\d+( pieces</p>)', rf"\g<1>{count}\g<2>", content)
    # Update <div id="lb-counter">1 / NN</div>
    content = re.sub(r'(<div id="lb-counter">1 / )\d+(</div>)', rf"\g<1>{count}\g<2>", content)

    if content == original:
        print("WARNING: No changes made — patterns not found.")
    else:
        GALLERY_HTML.write_text(content, encoding="utf-8")
        print(f"Updated gallery.html: COUNT = {count}")


def cmd_verify(args):
    """Verify gallery integrity."""
    all_nums = get_all_numbers()

    if not all_nums:
        print("ERROR: No images found!")
        sys.exit(1)

    print(f"Images found: {len(all_nums)} (#{pad(all_nums[0])} ... #{pad(all_nums[-1])})")

    # Check for gaps
    expected = set(range(1, all_nums[-1] + 1))
    actual = set(all_nums)
    missing = expected - actual
    extra = actual - expected

    if missing:
        print(f"  MISSING: {sorted(missing)}")
    else:
        print("  No gaps in sequence.")

    if extra:
        print(f"  EXTRA: {sorted(extra)}")

    # Check thumbnails
    thumb_nums = []
    for f in THUMBS_DIR.glob("kaleido-ink-*.webp"):
        match = re.search(r"kaleido-ink-(\d+)\.webp", f.name)
        if match:
            thumb_nums.append(int(match.group(1)))
    thumb_set = set(thumb_nums)

    missing_thumbs = actual - thumb_set
    extra_thumbs = thumb_set - actual

    if missing_thumbs:
        print(f"  MISSING THUMBS: {sorted(missing_thumbs)}")
    if extra_thumbs:
        print(f"  ORPHAN THUMBS: {sorted(extra_thumbs)}")
    if not missing_thumbs and not extra_thumbs:
        print("  All thumbnails match.")

    # Check for stray PNGs
    pngs = list(IMAGES_DIR.glob("*.png"))
    if pngs:
        print(f"  STRAY PNGs: {[p.name for p in pngs]}")
    else:
        print("  No stray PNG files.")

    # Check gallery.html COUNT
    if GALLERY_HTML.exists():
        content = GALLERY_HTML.read_text(encoding="utf-8")
        match = re.search(r"const\s+COUNT\s*=\s*(\d+)", content)
        if match:
            html_count = int(match.group(1))
            if html_count == len(all_nums):
                print(f"  gallery.html COUNT = {html_count} (matches)")
            else:
                print(f"  MISMATCH: gallery.html COUNT = {html_count}, actual = {len(all_nums)}")
                print(f"  Fix: python scripts/kaleido_gallery.py update-count --count {len(all_nums)}")
        else:
            print("  WARNING: Could not find COUNT in gallery.html")

    if not missing and not extra and not missing_thumbs and not extra_thumbs and not pngs:
        print("\nGallery is clean!")


def main():
    parser = argparse.ArgumentParser(
        description="Manage the kaleido-ink art gallery in class-ideas/"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # add
    p_add = subparsers.add_parser("add", help="Convert PNG(s) to WebP and add to gallery")
    p_add.add_argument("--png", nargs="+", required=True, help="Path(s) to PNG file(s)")
    p_add.set_defaults(func=cmd_add)

    # remove
    p_remove = subparsers.add_parser("remove", help="Delete an image by number")
    p_remove.add_argument("--num", type=int, required=True, help="Image number to remove")
    p_remove.set_defaults(func=cmd_remove)

    # renumber
    p_renumber = subparsers.add_parser("renumber", help="Close a gap by shifting numbers down")
    p_renumber.add_argument("--from", dest="from_num", type=int, required=True,
                            help="Gap starts at this number (shift everything after it down by 1)")
    p_renumber.set_defaults(func=cmd_renumber)

    # update-count
    p_count = subparsers.add_parser("update-count", help="Update COUNT in gallery.html")
    p_count.add_argument("--count", type=int, required=True, help="New total count")
    p_count.set_defaults(func=cmd_update_count)

    # verify
    p_verify = subparsers.add_parser("verify", help="Check gallery integrity")
    p_verify.set_defaults(func=cmd_verify)

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)

    args.func(args)


if __name__ == "__main__":
    main()
