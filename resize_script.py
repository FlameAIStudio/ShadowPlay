from PIL import Image
import os
import glob

def resize_images(directory, scale_factor=0.2):
    files = glob.glob(os.path.join(directory, "*.png"))
    for file_path in files:
        try:
            with Image.open(file_path) as img:
                # Calculate new dimensions
                width, height = img.size
                new_width = int(width * scale_factor)
                new_height = int(height * scale_factor)
                
                # Resize
                resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
                
                # Save, overwriting original
                resized_img.save(file_path, optimize=True)
                print(f"Resized {os.path.basename(file_path)}: {width}x{height} -> {new_width}x{new_height}")
        except Exception as e:
            print(f"Error processing {file_path}: {e}")

if __name__ == "__main__":
    resize_images("assets/images")
