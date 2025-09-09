def ft_filter(function, iterable):
    """
    Custom implementation of Python's built-in filter().

    Args:
        function (callable | None): Function to test each element, or None.
        iterable (iterable): The collection to filter.

    Returns:
        list: A list of elements for which function(item) is True,
              or truthy values if function is None.
    """
    lst = list()
    if function is None:
        lst = [item for item in iterable if item]
    else:
        lst = [item for item in iterable if function(item)]
    return lst
