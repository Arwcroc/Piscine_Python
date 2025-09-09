def slice_me(family: list, start: int, end: int) -> list:
    """
    Slice a 2D list while checking dimensions.

    Args:
        family (list): A 2D list.
        start (int): Start index.
        end (int): End index.

    Returns:
        list: The sliced 2D list.

    Raises:
        TypeError: If family is not a list of lists.
        ValueError: If rows have different lengths.
    """
    if not isinstance(family, list):
        raise TypeError("family must be a list")
    if not all(isinstance(row, list) for row in family):
        raise TypeError("all row must be list")
    row_len = len(family[0])
    for row in family:
        if len(row) != row_len:
            raise ValueError("length of all row must be equal")
    print(f"My shape is : ({len(family), row_len})")
    new_family = family[start:end]
    print(f"My new shape is : ({len(new_family), row_len})")
    return new_family
