from PIL import Image
import numpy as np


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
    except Exception:
        return False


def ft_load(path: str):
    """
    Load an image as a NumPy array.

    Args:
        path (str): File path.

    Returns:
        numpy.ndarray | None: The image data, or None if failed.
    """
    if not is_jpeg(path):
        print("Error: Unsupported file format. Only JPEG/JPG are allowed.")
        return None
    try:
        img = Image.open(path)
        print(f"Image format: {img.format}")
        img = img.convert('RGB')
        data = np.array(img)
        print(f"The shape of image is: {data.shape}")
        return data
    except FileNotFoundError:
        print(f"Error: File '{path}' not found.")
    except Exception as e:
        print(f"Error: {e}")
