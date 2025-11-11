from PIL import Image
import os

input_root = "disc_images"
output_root = "discs_out"
target_size = (600, 100)

for root, _, files in os.walk(input_root):
    for filename in files:
        if not filename.lower().endswith(".png"):
            continue

        input_path = os.path.join(root, filename)
        rel_path = os.path.relpath(root, input_root)
        output_dir = os.path.join(output_root, rel_path)
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, filename)

        img = Image.open(input_path).convert("RGBA")

        # Convert to grayscale
        r, g, b, a = img.split()
        gray = Image.merge("RGB", (r, g, b)).convert("L")
        img_gray = Image.merge("LA", (gray, a))

        # Resize to fit 600 by 100
        img_gray.thumbnail(target_size, Image.LANCZOS)

        # Transparent background canvas
        new_img = Image.new("LA", target_size, (0, 0))
        x = (target_size[0] - img_gray.width) // 2
        y = (target_size[1] - img_gray.height) // 2
        new_img.paste(img_gray, (x, y), img_gray)

        new_img.save(output_path)

print("Output saved under:", output_root)
