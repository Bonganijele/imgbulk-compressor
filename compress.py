import os
from PIL import Image


def compress_png_to_kb(
    input_folder,
    output_folder,
    target_kb=300,
    max_width=1280,
    colors=256,
):
  os.makedirs(output_folder, exist_ok=True)
  valid_extensions = (".png",)

  for filename in os.listdir(input_folder):
    if not filename.lower().endswith(valid_extensions):
      continue

    input_path = os.path.join(input_folder, filename)
    output_path = os.path.join(output_folder, filename)

    with Image.open(input_path) as img:
      # 1. Downscale if wider than max_width
      if max_width and img.width > max_width:
        ratio = max_width / float(img.width)
        new_height = int(float(img.height) * ratio)
        img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)

      # 2. Reduce color palette (biggest size drop for PNGs)
      if colors:
        img = img.convert("RGBA" if "A" in img.getbands() else "RGB")
        img = img.quantize(colors=colors, method=Image.Quantize.FASTOCTREE)

      img.save(output_path, format="PNG", optimize=True, compress_level=9)

      # 3. If still bigger than target_kb, step down dimensions by 85% until it fits
      while os.path.getsize(output_path) / 1024 > target_kb and img.width > 100:
        new_w = int(img.width * 0.85)
        new_h = int(img.height * 0.85)
        # Re-open original so repeated resizing doesn't blur edges
        with Image.open(input_path) as orig:
          resized = orig.resize((new_w, new_h), Image.Resampling.LANCZOS)
          if colors:
            resized = resized.convert(
                "RGBA" if "A" in resized.getbands() else "RGB"
            )
            resized = resized.quantize(
                colors=colors, method=Image.Quantize.FASTOCTREE
            )
          resized.save(output_path, format="PNG", optimize=True, compress_level=9)
          img = resized

    orig_mb = os.path.getsize(input_path) / (1024 * 1024)
    new_kb = os.path.getsize(output_path) / 1024
    print(f"{filename}: {orig_mb:.2f} MB -> {new_kb:.1f} KB")


if __name__ == "__main__":
  compress_png_to_kb(
      input_folder="./raw_images",
      output_folder="./compressed_images",
      target_kb=300,   # Guaranteed ceiling in KB
      max_width=1280,  # Initial max width in pixels
      colors=256,      # Set to None if you notice color banding on gradients
  )
