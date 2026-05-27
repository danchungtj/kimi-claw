from PIL import Image
import os

folders = [
    "research/images/adhd-supplementation",
    "research/images/gut-brain-adhd",
    "research/images/expertise-development"
]

max_width = 640

for folder in folders:
    if not os.path.exists(folder):
        continue
    print(f"\n=== {folder} ===")
    for f in os.listdir(folder):
        if f.endswith(".png"):
            path = os.path.join(folder, f)
            img = Image.open(path)
            
            # Resize if larger than max_width
            if img.width > max_width:
                ratio = max_width / img.width
                new_height = int(img.height * ratio)
                img = img.resize((max_width, new_height), Image.LANCZOS)
            
            # Save as JPG with compression
            jpg_path = path.replace(".png", ".jpg")
            img = img.convert("RGB")
            img.save(jpg_path, "JPEG", quality=75, optimize=True)
            size = os.path.getsize(jpg_path) / 1024
            print(f"  {f} -> {os.path.basename(jpg_path)}: {size:.0f} KB ({img.size[0]}x{img.size[1]})")

print("\nDone!")
