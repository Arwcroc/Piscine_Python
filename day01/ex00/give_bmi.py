def give_bmi(
    height: list[int | float], weight: list[int | float]
) -> list[int | float]:
    """
    Calculate BMI values from height and weight lists.

    Args:
        height (list[int | float]): Heights in meters.
        weight (list[int | float]): Weights in kilograms.

    Returns:
        list[int | float]: List of BMI values.

    Raises:
        ValueError: If height and weight lists have different lengths.
        TypeError: If elements are not int or float.
    """
    if len(height) != len(weight):
        raise ValueError("not the same size of list")
    for h, w in zip(height, weight):
        if not isinstance(h, (int, float)) or not isinstance(w, (int, float)):
            raise TypeError("Height and Weight must be int or float")
    return [w / (h ** 2) for h, w in zip(height, weight)]


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """
    Compare BMI values against a limit.

    Args:
        bmi (list[int | float]): List of BMI values.
        limit (int): Threshold to compare with.

    Returns:
        list[bool]: True if BMI > limit, else False.

    Raises:
        TypeError: If limit is not int or BMI contains non-numeric values.
    """
    if not isinstance(limit, int):
        raise TypeError("Limit must be int")
    for b in bmi:
        if not isinstance(b, (int, float)):
            raise TypeError("Element of BMI must be int or float")
    return [b > limit for b in bmi]
