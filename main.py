import os
import glob
from rembg import remove
from PIL import Image

def process_single_image(input_path, output_path):
    """Processes a single image and saves the result."""
    try:
        print(f"Processing: {input_path}...")
        input_image = Image.open(input_path)
        output_image = remove(input_image)
        output_image.save(output_path)
        print(f"  -> Saved to: {output_path}")
    except Exception as e:
        print(f"  -> Error processing {input_path}: {e}")

def process_folder(input_folder, output_folder):
    """Loops through a folder, processes all images, and saves them to an output folder."""
    # Create output folder if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"Created output folder: {output_folder}")

    # Look for common image extensions (both lowercase and uppercase)
    extensions = ('*.jpg', '*.jpeg', '*.png', '*.JPG', '*.JPEG', '*.PNG')
    image_files = []
    for ext in extensions:
        image_files.extend(glob.glob(os.path.join(input_folder, ext)))

    if not image_files:
        print(f"No images found in '{input_folder}'.")
        return

    print(f"Found {len(image_files)} image(s). Starting batch processing...\n")
    
    for input_path in image_files:
        # Extract the original file name and create a new .png name
        filename = os.path.basename(input_path)
        name, _ = os.path.splitext(filename)
        output_path = os.path.join(output_folder, f"{name}_nobg.png")
        
        process_single_image(input_path, output_path)

if __name__ == "__main__":
    # ==========================================
    # SETTINGS: Change these variables to test
    # ==========================================
    
    # INPUT_PATH can be a file (e.g., 'photo.jpg') OR a folder (e.g., 'my_photos')
    INPUT_PATH = 'Background Remover/datasets/image1.jpeg' 
    
    # If INPUT is a file, this should be the output file name (e.g., 'result.png')
    # If INPUT is a folder, this should be the output folder name (e.g., 'output_images')
    OUTPUT_PATH = 'Background Remover/output/image1_cleared.png'

    # ==========================================
    
    # Smart detection logic
    if os.path.isfile(INPUT_PATH):
        print("--- Detected Single File Input ---")
        # Enforce .png extension for a single file output
        if not OUTPUT_PATH.lower().endswith('.png'):
            OUTPUT_PATH = os.path.splitext(OUTPUT_PATH)[0] + '.png'
        process_single_image(INPUT_PATH, OUTPUT_PATH)
        
    elif os.path.isdir(INPUT_PATH):
        print("--- Detected Folder Input ---")
        process_folder(INPUT_PATH, OUTPUT_PATH)
        
    else:
        print(f"Error: '{INPUT_PATH}' does not exist. Please check the path and try again.")