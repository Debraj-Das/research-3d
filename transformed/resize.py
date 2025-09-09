from PIL import Image

def resize_image(input_image_path, output_image_path, size):
    """
    Resize an image to a specified size.

    Args:
        input_image_path (str): Path to the original image.
        output_image_path (str): Path to save the resized image.
        size (tuple): A tuple (width, height) for the new size.
    """
    try:
        with Image.open(input_image_path) as img:
            img = img.resize(size)
            img.save(output_image_path)
            print(f"Image resized and saved to {output_image_path}")
    except FileNotFoundError:
        print(f"Error: The file at {input_image_path} was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example usage
input_path = './img/test/test_01.jpg'
output_path = './resized_image.jpg'
new_size = (1200, 800)  # New dimensions: 800 pixels wide, 600 pixels high

resize_image(input_path, output_path, new_size)
