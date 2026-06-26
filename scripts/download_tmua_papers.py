#!/usr/bin/env python3
"""
Download TMUA past papers from UAT-UK (esat-tmua.ac.uk) and PMT (physicsandmathstutor.com).
Deduplicates by filename — PMT mirrors parts of the UAT-UK archive, so we keep the
first-sourced copy and skip duplicates.

Run:
    python scripts/download_tmua_papers.py

Output directory: research/tmua-past-papers/
"""
import os
import re
import urllib.request
import urllib.error
import ssl
from pathlib import Path
from collections import OrderedDict

# ── Config ──────────────────────────────────────────────────────
OUTPUT_DIR = Path("research/tmua-past-papers")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

ssl_ctx = ssl.create_default_context()
ssl_ctx.check_hostname = False
ssl_ctx.verify_mode = ssl.CERT_NONE

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

# ── Source 1: UAT-UK TMUA archive (2016–2023) ───────────────────
# The preparation materials page lists papers from 2016 through 2024.
# These are the official Cambridge Assessment / UAT-UK papers.
# Base URL pattern: https://esat-tmua.ac.uk/wp-content/uploads/...
# But the page renders them via JS. We can construct the known URL pattern
# from the Cambridge Assessment Admissions Testing archive.
UATUK_BASE = "https://esat-tmua.ac.uk"

# Known UAT-UK TMUA paper filenames (from the page listing):
# Format: TMUA-Paper-{1|2}-{year}.pdf, TMUA-{year}-Answer-Key.pdf,
#         TMUA-{year}-Paper-{1|2}-worked-answers.pdf
# Plus specimen papers: TMUA-specimen-paper-1.pdf, etc.
#
# These files are hosted at:
# https://esat-tmua.ac.uk/wp-content/uploads/{year}/{month}/{filename}
# But the exact paths vary. We'll scrape the page HTML for actual hrefs.

def fetch_page(url):
    """Fetch a URL and return decoded text."""
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30, context=ssl_ctx) as resp:
        return resp.read().decode("utf-8", errors="replace")


def extract_pdf_links(html, base_url):
    """Extract all .pdf hrefs from HTML, resolve relative URLs."""
    # Match href="..." containing .pdf
    pattern = re.compile(r'href=["\']([^"\']+\.pdf)["\']', re.IGNORECASE)
    links = []
    for match in pattern.finditer(html):
        href = match.group(1)
        if href.startswith("http"):
            links.append(href)
        elif href.startswith("/"):
            # Resolve relative to base
            from urllib.parse import urljoin
            links.append(urljoin(base_url, href))
        else:
            from urllib.parse import urljoin
            links.append(urljoin(base_url + "/", href))
    return links


def name_from_url(url):
    """Extract a clean filename from a URL."""
    name = url.rsplit("/", 1)[-1]
    # Remove query params
    name = name.split("?")[0]
    return name


def download_file(url, dest_dir):
    """Download a file, return (name, success, skipped)."""
    name = name_from_url(url)
    dest = dest_dir / name

    if dest.exists():
        return name, True, "skipped (exists)"

    try:
        req = urllib.request.Request(clean_url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=60, context=ssl_ctx) as resp:
            data = resp.read()
        dest.write_bytes(data)
        return name, True, f"OK ({len(data)} bytes)"
    except urllib.error.HTTPError as e:
        return name, False, f"HTTP {e.code}"
    except Exception as e:
        return name, False, str(e)[:60]


def main():
    seen = set()  # track filenames for dedup
    all_links = OrderedDict()  # preserve order, dedup by filename

    # ── Source 1: UAT-UK official archive ────────────────────────
    print("=" * 60)
    print("SOURCE 1: UAT-UK (esat-tmua.ac.uk)")
    print("=" * 60)

    # The preparation materials page
    prep_url = "https://esat-tmua.ac.uk/tmua-preparation-materials/"
    try:
        html = fetch_page(prep_url)
        pdfs = extract_pdf_links(html, prep_url)
        # Also check the /prepare/ page
        html2 = fetch_page("https://esat-tmua.ac.uk/prepare/")
        pdfs2 = extract_pdf_links(html2, "https://esat-tmua.ac.uk/prepare/")
        pdfs.extend(pdfs2)
    except Exception as e:
        print(f"  WARNING: Could not fetch UAT-UK page: {e}")
        pdfs = []

    # Filter to TMUA papers only
    uatuk_pdfs = [p for p in pdfs if "tmua" in p.lower()]
    print(f"  Found {len(uatuk_pdfs)} TMUA PDF links")
    for link in uatuk_pdfs:
        name = name_from_url(link)
        if name not in seen:
            seen.add(name)
            all_links[name] = ("UAT-UK", link)
            print(f"    → {name}")

    # ── Source 2: Physics & Maths Tutor ──────────────────────────
    print()
    print("=" * 60)
    print("SOURCE 2: Physics & Maths Tutor (physicsandmathstutor.com)")
    print("=" * 60)

    pmt_url = "https://www.physicsandmathstutor.com/admissions/tmua/"
    try:
        html = fetch_page(pmt_url)
        pmt_pdfs = extract_pdf_links(html, pmt_url)
    except Exception as e:
        print(f"  WARNING: Could not fetch PMT page: {e}")
        pmt_pdfs = []

    pmt_pdfs = [p for p in pmt_pdfs if "tmua" in p.lower()]
    print(f"  Found {len(pmt_pdfs)} TMUA PDF links")
    new_from_pmt = 0
    for link in pmt_pdfs:
        name = name_from_url(link)
        if name not in seen:
            seen.add(name)
            all_links[name] = ("PMT", link)
            new_from_pmt += 1
            print(f"    → {name}")
    print(f"  {new_from_pmt} new (non-duplicate) files from PMT")

    # ── Also grab PMT TMUA solutions (separate page structure) ───
    # PMT has a /Solutions/ subdirectory with worked answers
    # Many are at: https://pmt.physicsandmathstutor.com/download/Admissions/TMUA/
    # We'll try to fetch the index or common known files
    pmt_solutions_base = "https://pmt.physicsandmathstutor.com/download/Admissions/TMUA/"
    # Known PMT file patterns: Papers/, Solutions/, Specification/
    # Let's try the known paper naming pattern
    known_pmt_files = []
    for year in range(2016, 2024):
        for paper in [1, 2]:
            known_pmt_files.append(f"{pmt_solutions_base}Papers/TMUA%20{year}%20Paper%20{paper}.pdf")
        known_pmt_files.append(f"{pmt_solutions_base}Papers/TMUA%20{year}%20Answer%20Key.pdf")
    # Also specimen/sample
    for spec in ["Specimen%20Paper%201", "Specimen%20Paper%202",
                 "Practice%20Paper%201", "Practice%20Paper%202"]:
        known_pmt_files.append(f"{pmt_solutions_base}Papers/TMUA%20{spec}.pdf")

    print()
    print("=" * 60)
    print("SOURCE 2b: PMT known file patterns (Papers/)")
    print("=" * 60)
    pmt_new2 = 0
    for link in known_pmt_files:
        name = name_from_url(link).replace("%20", " ")
        if name not in seen:
            seen.add(name)
            all_links[name] = ("PMT-direct", link)
            pmt_new2 += 1
            print(f"    → {name}")
    print(f"  {pmt_new2} additional PMT files via known patterns")

    # ── Download ─────────────────────────────────────────────────
    print()
    print("=" * 60)
    print(f"DOWNLOADING {len(all_links)} unique files to {OUTPUT_DIR}/")
    print("=" * 60)

    ok_count = 0
    fail_count = 0
    skip_count = 0

    for i, (name, (source, url)) in enumerate(all_links.items(), 1):
        # Clean filename for Windows
        safe_name = name.replace("%20", " ")
        # Re-derive the URL (may have %20 encoding)
        safe_url = url.replace("%20", " ")

        print(f"  [{i:3d}/{len(all_links)}] {source:12s} {safe_name[:70]}", end=" ")
        fname, success, status = download_file(safe_url, OUTPUT_DIR)
        print(status)
        if status.startswith("OK"):
            ok_count += 1
        elif status.startswith("skipped"):
            skip_count += 1
        else:
            fail_count += 1
            # Try with %20 encoding
            fname2, success2, status2 = download_file(url, OUTPUT_DIR)
            if status2.startswith("OK"):
                print(f"         (retry with encoded URL) {status2}")
                ok_count += 1
                fail_count -= 1

    # ── Summary ──────────────────────────────────────────────────
    print()
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"  Unique files discovered: {len(all_links)}")
    print(f"  Downloaded:              {ok_count}")
    print(f"  Skipped (already exist): {skip_count}")
    print(f"  Failed:                  {fail_count}")
    print(f"  Output directory:        {OUTPUT_DIR.resolve()}")

    # List by source
    by_source = {}
    for name, (source, url) in all_links.items():
        by_source.setdefault(source, []).append(name)
    print()
    for src, names in by_source.items():
        print(f"  {src}: {len(names)} files")
    print()
    print("  Total files on disk:")
    for f in sorted(OUTPUT_DIR.iterdir()):
        if f.suffix == ".pdf":
            print(f"    {f.stat().st_size:>10,d}  {f.name}")


if __name__ == "__main__":
    main()
