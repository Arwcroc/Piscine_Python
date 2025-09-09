import numpy as np
import matplotlib.pyplot as plt


def ft_rotate(data: any, crop_size):
    """
    Crop the center of an image and rotate it (transpose).

    Args:
        data (numpy.ndarray): Image data as an array.
        crop_size (tuple): (height, width) for cropping.

    Returns:
        numpy.ndarray | None: Rotated grayscale image, or None if failed.
    """
    try:
        height, width, channels = data.shape
        crop_y, crop_x = crop_size
        start_x = width // 2 - crop_x // 2
        start_y = height // 2 - crop_y // 2
        rotated = data[start_y:start_y+crop_y, start_x:start_x+crop_x, 0]
        rotated = np.transpose(rotated)
        print(f"New shape after Transpose: {rotated.shape}")
        print(rotated)
        plt.imshow(rotated, cmap="gray")
        plt.show()
        return rotated
    except Exception as e:
        print(f"Error while zooming the image: {e}")
        return None
