import sys
from ft_filter import ft_filter


def is_integer(num: any) -> bool:
    """
    Check if the given value can be converted to an integer.

    Args:
        num (any): The value to check.

    Returns:
        bool: True if num is an integer, False otherwise.
    """
    try:
        int(num)
    except ValueError:
        return False
    return True


def is_safe_string(string: str) -> bool:
    """
    Check if a string contains only alphanumeric characters and spaces.

    Args:
        string (str): The string to validate.

    Returns:
        bool: True if safe, False otherwise.
    """
    return all(char.isalnum() or char == " " for char in string)


def main():
    """
    Entry point of the program.
    Filters words longer than a given length from a string.
    """
    assert len(sys.argv) == 3, "the arguments are bad"
    assert is_integer(sys.argv[2]), "the arguments are bad"
    assert is_safe_string(sys.argv[1]), "the arguments are bad"

    string = sys.argv[1]
    n = int(sys.argv[2])
    words = string.split()
    filtered = ft_filter(lambda word: len(word) > n, words)
    print(filtered)


if __name__ == "__main__":
    try:
        main()
    except AssertionError as err:
        print(f"{err.__class__.__name__}: {err}")
    except BaseException as err:
        print(f"Error: {err.__class__.__name__}")
