from PIL import Image
import numpy as np
from zoom import ft_zoom
import sys


def is_jpeg(path: str) -> bool:
    """
    Check if a file is JPEG by signature.

    Args:
        path (str): File path.

    Returns:
        bool: True if JPEG, False otherwise.
    """
    try:
        with open(path, 'rb') as f:
            start = f.read(2)
            f.seek(-2, 2)
            end = f.read(2)
            return start == b'\xff\xd8' and end == b'\xff\xd9'
    except Exception as e:
        print(f"Error checking JPEG signature: {e}")
        return False


def ft_load(path: str, crop_size):
    """
    Load an image as a NumPy array and apply zoom.

    Args:
        path (str): File path.
        crop_size (tuple): (height, width) for cropping.

    Returns:
        numpy.ndarray | None: Zoomed image data, or None if failed.
    """
    if not is_jpeg(path):
        print("Error: Unsupported file format. Only JPEG/JPG are allowed.")
        return None
    try:
        img = Image.open(path)
        img = img.convert('RGB')
        data = np.array(img)
        print(f"The shape of image is: {data.shape}")
        print(data)
        zoomed = ft_zoom(data, crop_size)
        return zoomed
    except FileNotFoundError:
        print(f"Error: File '{path}' not found.")
    except Exception as e:
        print(f"Error: {e}")


def main():
    """Main function expecting arguments: path height width"""
    path = sys.argv[1]
    try:
        height = int(sys.argv[2])
        width = int(sys.argv[3])
    except ValueError:
        print("Error: height and width must be integers.")
        return

    ft_load(path, (height, width))


if __name__ == "__main__":
    main()
