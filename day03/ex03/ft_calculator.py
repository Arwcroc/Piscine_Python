class calculator:
    def __init__(self, vector):
        self.values = [float(x) for x in vector]

    def __add__(self, object) -> None:
        result = [x + object for x in self.values]
        print(result)
        return None

    def __mul__(self, object) -> None:
        result = [x * object for x in self.values]
        print(result)
        return None

    def __sub__(self, object) -> None:
        result = [x - object for x in self.values]
        print(result)
        return None

    def __truediv__(self, object) -> None:
        if object == 0.0:
            raise ZeroDivisionError("division by zero")
        result = [x / object for x in self.values]
        print(result)
        return None
