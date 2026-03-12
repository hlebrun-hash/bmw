from PIL import Image
import os

images = ["teste1.png", "teste2.png"]
for img_name in images:
    if os.path.exists(img_name):
        img = Image.open(img_name)
        # Convert RGBA to RGB if needed, WebP supports RGBA but let's compress it well
        # We can just save it as webp with high compression
        out_name = img_name.replace(".png", ".webp")
        img.save(out_name, "webp", quality=60, method=6)
        print(f"Compressed {img_name} to {out_name}")
