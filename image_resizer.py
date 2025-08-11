import os
from PIL import Image

def resize_images(input_folder, output_folder, new_size=(800, 600), new_format=None):
    
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for filename in os.listdir(input_folder):
        file_path = os.path.join(input_folder, filename)
        
        try:
            with Image.open(file_path) as img:
                img_resized = img.resize(new_size)
                
                # Decide format and file extension
                format_to_save = new_format if new_format else img.format
                file_name, _ = os.path.splitext(filename)
                output_file = os.path.join(output_folder, f"{file_name}.{format_to_save.lower()}")
                
                img_resized.save(output_file, format=format_to_save)
                print(f"Resized and saved: {output_file}")
        except Exception as e:
            print(f"Skipping {filename} due to error: {e}")

if __name__ == "__main__":
    input_folder = r"C:\Users\Dell\Documents\visualcode\image-resizer-tool\images_input"
    output_folder = r"C:\Users\Dell\Documents\visualcode\image-resizer-tool\images_output"
    resize_images(input_folder, output_folder, new_size=(500, 500), new_format="PNG")
