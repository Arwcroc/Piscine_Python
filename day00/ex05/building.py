import sys


def calcSentence(string):
    """
    Count uppercase, lowercase, punctuation, spaces, and digits in a string.

    Args:
        string (str): The input text to analyze.

    Returns:
        tuple: A tuple (upper, lower, punctuation, space, digit).
    """
    upper = sum(1 for char in string if char.isupper())
    lower = sum(1 for char in string if char.islower())
    space = sum(1 for char in string if char.isspace())
    digit = sum(1 for char in string if char.isdigit())
    punctuation = sum(
        1 for char in string if not char.isalnum() and not char.isspace()
    )
    return upper, lower, punctuation, space, digit


def main():
    """
    Entry point of the program.
    Reads input from command line or stdin and prints text statistics.
    """
    if len(sys.argv) == 1:
        try:
            print("What is the text to count?")
            string = sys.stdin.readline()
            if string and string[-1] != '\n':
                print("")
        except EOFError:
            return
    elif len(sys.argv) == 2:
        string = sys.argv[1]
    else:
        raise AssertionError("more than one argument is provided")
    upper, lower, punctuation, space, digit = calcSentence(string)
    print(
        f"The text contains {len(string)} characters:\n"
        f"{upper} upper letters\n"
        f"{lower} lower letters\n"
        f"{punctuation} punctuation marks\n"
        f"{space} spaces\n"
        f"{digit} digits"
    )


if __name__ == '__main__':
    main()
