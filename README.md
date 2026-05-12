# 🖼️ Background Remover

A simple Python tool to automatically remove backgrounds from images — supports both single files and batch folder processing.

---

## Features

- **Single image processing** — remove the background from one image at a time
- **Batch processing** — process an entire folder of images in one run
- **Auto output naming** — processed files are saved with a `_nobg.png` suffix
- **Multiple formats supported** — JPG, JPEG, and PNG (case-insensitive)
- **Transparent output** — results are saved as PNG files with a transparent background

---

## Requirements

- Python 3.7+
- [rembg](https://github.com/danielgatis/rembg)
- [Pillow](https://python-pillow.org/)

Install dependencies:

```bash
pip install rembg Pillow
```

> **Note:** `rembg` will automatically download the AI model (~170 MB) on first run.
but this already in project with name "u2net.onnx" must insert in this path: "C:/Users/<"pc-name">/.u2net/"

---

## Usage

All configuration is done by editing the `SETTINGS` section at the bottom of `main.py`:

```python
INPUT_PATH = 'path/to/your/image.jpg'   # file or folder
OUTPUT_PATH = 'path/to/output.png'       # output file or folder
```

Then run:

```bash
python main.py
```

The script automatically detects whether `INPUT_PATH` is a file or a folder and handles it accordingly.

---

## Examples

### Single Image

```python
INPUT_PATH = 'datasets/portrait.jpg'
OUTPUT_PATH = 'output/portrait_nobg.png'
```

```
--- Detected Single File Input ---
Processing: photos/portrait.jpg...
  -> Saved to: output/portrait_nobg.png
```

### Batch Folder

```python
INPUT_PATH = 'datasets/'
OUTPUT_PATH = 'output/'
```

```
--- Detected Folder Input ---
Found 5 image(s). Starting batch processing...

Processing: photos/cat.jpg...
  -> Saved to: output/cat_nobg.png
Processing: photos/dog.png...
  -> Saved to: output/dog_nobg.png
...
```

---

## Project Structure

```
Background Remover/
├── main.py          # Main script
├── datasets/        # Input images
└── output/          # Processed images (auto-created)
```

---

## Notes

- Output is always saved as `.png` to preserve transparency.
- If the output folder doesn't exist, it will be created automatically.
- Errors on individual images (e.g. corrupted files) are logged and skipped — the rest of the batch continues.

---

## License

MIT