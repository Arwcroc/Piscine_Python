import numpy as np
import matplotlib.pyplot as plt


def ft_invert(array: np.ndarray) -> np.ndarray:
    """
    Invert image colors.

    Args:
        array (numpy.ndarray): Image data.

    Returns:
        numpy.ndarray: Inverted image.
    """
    array = 255 - array
    plt.imshow(array)
    plt.title("Invert")
    plt.axis("off")
    plt.show()
    return array


def ft_red(array: np.ndarray) -> np.ndarray:
    """
    Keep only the red channel of an image.

    Args:
        array (numpy.ndarray): Image data.

    Returns:
        numpy.ndarray: Red-filtered image.
    """
    red_array = array.copy()
    red_array[:, :, 1] = 0
    red_array[:, :, 2] = 0
    plt.imshow(red_array)
    plt.title("Red")
    plt.axis("off")
    plt.show()
    return red_array


def ft_green(array: np.ndarray) -> np.ndarray:
    """
    Keep only the green channel of an image.

    Args:
        array (numpy.ndarray): Image data.

    Returns:
        numpy.ndarray: Green-filtered image.
    """
    green_array = array.copy()
    green_array[:, :, 0] = 0
    green_array[:, :, 2] = 0
    plt.imshow(green_array)
    plt.title("Green")
    plt.axis("off")
    plt.show()
    return green_array


def ft_blue(array: np.ndarray) -> np.ndarray:
    """
    Keep only the blue channel of an image.

    Args:
        array (numpy.ndarray): Image data.

    Returns:
        numpy.ndarray: Blue-filtered image.
    """
    blue_array = array.copy()
    blue_array[:, :, 0] = 0
    blue_array[:, :, 1] = 0
    plt.imshow(blue_array)
    plt.title("Blue")
    plt.axis("off")
    plt.show()
    return blue_array


def ft_grey(array: np.ndarray) -> np.ndarray:
    """
    Convert an image to grayscale.

    Args:
        array (numpy.ndarray): Image data.

    Returns:
        numpy.ndarray: Grayscale image.
    """
    gray_array = np.dot(array[..., :3], [0.2989, 0.5870, 0.1140])
    plt.imshow(gray_array, cmap="gray")
    plt.title("Grey")
    plt.axis("off")
    plt.show()
    return gray_array
