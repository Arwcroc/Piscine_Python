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
        print(f"The shape of image is: {zoomed.shape}")
        print(zoomed) 
        return zoomed
    except Exception as e:
        print(f"Error while zooming the image: {e}")
        return None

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
        rotated = np.transpose(ft_zoom(data, crop_size))
        print(f"New shape after Transpose: {rotated.shape}") 
        print(rotated) 
        plt.imshow(rotated, cmap="gray") 
        plt.show() 
        return rotated 
    except Exception as e: 
        print(f"Error while rotate the image: {e}")
        return None

# import numpy as np
# import matplotlib.pyplot as plt


# def ft_rotate(data: any, crop_size):
#     """
#     Crop the center of an image and rotate it (transpose).

#     Args:
#         data (numpy.ndarray): Image data as an array.
#         crop_size (tuple): (height, width) for cropping.

#     Returns:
#         numpy.ndarray | None: Rotated grayscale image, or None if failed.
#     """
#     try:
#         height, width, channels = data.shape
#         crop_y, crop_x = crop_size
#         start_x = width // 2 - crop_x // 2
#         start_y = height // 2 - crop_y // 2
#         cropped = data[start_y:start_y+crop_y, start_x:start_x+crop_x, 0]
#         print(f"The shape of image is: {cropped.shape}")
#         print(cropped)
#         rotated = cropped.T
#         print(f"New shape after Transpose: {rotated.shape}")
#         print(rotated)
#         plt.imshow(rotated, cmap="gray")
#         plt.show()
#         return rotated
#     except Exception as e:
#         print(f"Error while rotate the image: {e}")
#         return None
