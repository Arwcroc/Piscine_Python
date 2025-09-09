import numpy as np
import matplotlib.pyplot as plt


def ft_zoom(data: any, crop_size):
    """
    Crop the center of an image and display it in grayscale.

    Args:
        data (numpy.ndarray): Image data as an array.
        crop_size (tuple): (height, width) of the crop.

    Returns:
        numpy.ndarray | None: Zoomed grayscale image, or None if failed.
    """
    try:
        height, width, channels = data.shape
        crop_y, crop_x = crop_size
        start_x = width // 2 - crop_x // 2
        start_y = height // 2 - crop_y // 2
        zoomed = data[start_y:start_y+crop_y, start_x:start_x+crop_x, 0]
        zoomed = np.expand_dims(zoomed, axis=2)
        print(f"New shape after slicing: {zoomed.shape}")
        print(zoomed)
        plt.imshow(zoomed, cmap="gray")
        plt.show()
        return zoomed
    except Exception as e:
        print(f"Error while zooming the image: {e}")
        return None
