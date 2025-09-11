import sys


morse_dict = {
    'A': '.-',
    'B': '-...',
    'C': '-.-.',
    'D': '-..',
    'E': '.',
    'F': '..-.',
    'G': '--.',
    'H': '....',
    'I': '..',
    'J': '.---',
    'K': '-.-',
    'L': '.-..',
    'M': '--',
    'N': '-.',
    'O': '---',
    'P': '.--.',
    'Q': '--.-',
    'R': '.-.',
    'S': '...',
    'T': '-',
    'U': '..-',
    'V': '...-',
    'W': '.--',
    'X': '-..-',
    'Y': '-.--',
    'Z': '--..',

    '0': '-----',
    '1': '.----',
    '2': '..---',
    '3': '...--',
    '4': '....-',
    '5': '.....',
    '6': '-....',
    '7': '--...',
    '8': '---..',
    '9': '----.',

    ' ': '/'
}


def is_safe_string(string: str) -> bool:
    """
    Check if a string contains only alphanumeric characters and spaces.

    Args:
        string (str): The string to validate.

    Returns:
        bool: True if safe, False otherwise.
    """
    return all(char.isalnum() or char == " " for char in string)


def text_to_morse(text):
    """
    Convert a text string to Morse code.

    Args:
        text (str): The input text.

    Returns:
        str: The Morse code translation.
    """
    text = text.upper()
    return ' '.join(morse_dict.get(char, '?') for char in text)


def main():
    try:
        assert len(sys.argv) == 2, "the arguments are bad"
        arg = sys.argv[1]
        assert is_safe_string(arg), "the arguments are bad"
        print(text_to_morse(arg))
    except AssertionError as err:
        print(f"{err.__class__.__name__}: {err}")
    except BaseException as err:
        print(f"Error: {err.__class__.__name__}")


if __name__ == '__main__':
    main()
