from PIL import Image
import os

folder = "research/images/gut-brain-adhd"

for f in os.listdir(folder):
    if f.endswith(".png"):
        path = os.path.join(folder, f)
        img = Image.open(path)
        # Resize to max 960px width maintaining aspect ratio
        max_width = 960
        ratio = max_width / img.width
        new_height = int(img.height * ratio)
        if img.width > max_width:
            img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
        # Save as JPG with high compression
        jpg_path = path.replace(".png", ".jpg")
        img = img.convert("RGB")
        img.save(jpg_path, "JPEG", quality=80, optimize=True)
        size = os.path.getsize(jpg_path) / 1024
        print(f"{f} -> {os.path.basename(jpg_path)}: {size:.1f} KB")

print("\nDone!")
