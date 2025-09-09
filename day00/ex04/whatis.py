import sys

try:
    if len(sys.argv) == 1:
        print()
    else:
        error_msg = "more than one argument is provided"
        assert len(sys.argv) == 2, AssertionError(error_msg)
        try:
            arg = int(sys.argv[1])
        except ValueError:
            raise AssertionError("argument is not an integer")
        print("I'm Even." if arg % 2 == 0 else "I'm Odd.")
except AssertionError as e:
    print(f"AssertionError: {e}")
