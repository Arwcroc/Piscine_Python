def ft_tqdm(lst: range) -> None:
    """
    Custom implementation of a progress bar generator.

    Args:
        lst (range): The range of values to iterate over.

    Yields:
        int: The next value in the range.
    """
    total = len(lst)
    bar_width = 60
    for i, val in enumerate(lst, 1):
        percentage = int(i / total * 100)
        filled = int(i / total * bar_width)
        bar = "█" * (filled) + " " * (bar_width - filled)
        print(f"\r{percentage:3}%|{bar}| {i}/{total}", end=" ")
        yield val
