from PIL import Image

def compress_image(input_image_path, output_image_path, quality, size=None):
    """
    Compress and optionally resize an image.

    Args:
        input_image_path (str): Path to the original image.
        output_image_path (str): Path to save the compressed image.
        quality (int): An integer from 1 to 95 representing the compression quality.
                       Higher is better quality, larger file size.
        size (tuple, optional): A tuple (width, height) to resize the image to.
                                If None, the original size is used.
    """
    try:
        with Image.open(input_image_path) as img:
            if size:
                img = img.resize(size, Image.Resampling.LANCZOS)
            
            # Save with specified quality
            img.save(output_image_path, optimize=True, quality=quality)
            print(f"Image compressed and saved to {output_image_path}")
    except FileNotFoundError:
        print(f"Error: The file at {input_image_path} was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example usage for compression
input_path_comp = './img/test/test_01.jpg'
output_path_comp = 'compressed_image.jpg'
compression_quality = 85

compress_image(input_path_comp, output_path_comp, compression_quality)

# Example combining resize and compression
input_path_both = './img/test/test_01.jpg'
output_path_both = './resized_compressed_image.jpg'
new_size_both = (1200, 800)
compression_quality_both = 80

compress_image(input_path_both, output_path_both, compression_quality_both, size=new_size_both)
