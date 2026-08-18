import subprocess
import os
from pathlib import Path

# Base URL pattern
base_url = "https://caps2.b-cdn.net/201/1-mission-impossible-ghost/full/ghost-protocol-movie-screencaps.com-{N}.jpg"

# Base output directory
base_dir = Path("E:/AI CODING/= DAN PROJECTS/kimi-claw/quiz/simon-pegg/ice_age/dense_samples/ghost_protocol")

# Define ranges with their subdirectories
ranges = [
    {"name": "range1_imf_hq", "start": 750, "end": 2250, "step": 80},
    {"name": "range2_dubai", "start": 4500, "end": 7500, "step": 80},
    {"name": "range3_mumbai", "start": 8250, "end": 10500, "step": 80},
    {"name": "range4_final", "start": 12000, "end": 14250, "step": 80},
]

headers = [
    "-H", "User-Agent: curl/8.0",
    "-H", "Referer: https://movie-screencaps.com/"
]

total_downloaded = 0

for range_info in ranges:
    range_name = range_info["name"]
    start = range_info["start"]
    end = range_info["end"]
    step = range_info["step"]
    
    output_dir = base_dir / range_name
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"\n=== Processing {range_name} (images {start} to {end}, every {step}th) ===")
    
    image_numbers = list(range(start, end + 1, step))
    range_downloaded = 0
    
    for img_num in image_numbers:
        url = base_url.format(N=img_num)
        filename = f"ghost-protocol-movie-screencaps.com-{img_num}.jpg"
        output_path = output_dir / filename
        
        # Skip if already downloaded
        if output_path.exists():
            print(f"  [SKIP] {filename} (already exists)")
            range_downloaded += 1
            continue
        
        # Download using curl
        cmd = ["curl", "-o", str(output_path), "-L", "--silent"] + headers + [url]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0 and output_path.exists():
            file_size = output_path.stat().st_size
            if file_size > 1000:  # Check if file is not too small (likely valid image)
                print(f"  [OK] {filename} ({file_size} bytes)")
                range_downloaded += 1
            else:
                print(f"  [FAIL] {filename} (file too small: {file_size} bytes)")
                output_path.unlink()  # Remove invalid file
        else:
            print(f"  [FAIL] {filename} (curl error: {result.returncode})")
    
    print(f"  Range complete: {range_downloaded} images downloaded")
    total_downloaded += range_downloaded

print(f"\n=== ALL DOWNLOADS COMPLETE ===")
print(f"Total images downloaded: {total_downloaded}")

# List all downloaded files
print(f"\n=== DOWNLOADED FILES SUMMARY ===")
for range_info in ranges:
    range_name = range_info["name"]
    output_dir = base_dir / range_name
    if output_dir.exists():
        files = sorted([f.name for f in output_dir.glob("*.jpg")])
        print(f"\n{range_name}: {len(files)} files")
        for f in files:
            print(f"  - {f}")
