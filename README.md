# PNG Batch Compressor (MB to KB)

A lightweight Python script built with **Pillow** to batch-compress large PNG files from megabytes (MB) down to a target kilobyte (KB) limit while preserving transparency.

---

## How It Works

To reduce multi-megabyte PNGs to kilobytes without losing alpha transparency, the script applies three stages in order:

1. **Initial Downscale (`max_width`):** Resizes images wider than `max_width` using Lanczos resampling while keeping the original aspect ratio.
2. **Color Quantization (`colors=256`):** Converts the image to an indexed 256-color palette via `FASTOCTREE`, cutting file size by 60–80% while retaining transparency.
3. **Target KB Enforcement (`target_kb`):** If the saved PNG still exceeds `target_kb`, the script iteratively scales dimensions down by 15% from the original source image until the file fits under the ceiling.

---

## Setup & Usage

### 1. Install Dependencies
```bash
pip install Pillow
```

### 2. Folder Structure
Place your source PNG files inside a `raw_images` folder in the same directory as the script:
```text
project/
├── compress_png.py
└── raw_images/
    ├── image1.png
    └── image2.png
```


### 4. Run the Script
```bash
python compress_png.py
```
Compressed files will be saved automatically to `./compressed_images/`.

---

## Configuration Reference

| Parameter | Default | Description |
| :--- | :--- | :--- |
| `input_folder` | `"./raw_images"` | Directory containing source `.png` files. |
| `output_folder` | `"./compressed_images"` | Destination directory created automatically if missing. |
| `target_kb` | `300` | Maximum allowed output file size in kilobytes (KB). |
| `max_width` | `1280` | Maximum initial width in pixels before aspect-ratio scaling. |
| `colors` | `256` | Palette size (`2`–`256`). Set to `None` for lossless colors (larger files). |
