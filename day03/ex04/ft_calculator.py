class calculator:
    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        result = sum(x * y for x, y in zip(V1, V2))
        print(f"Dot product is {result}")
        return None

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        result = [float(x + y) for x, y in zip(V1, V2)]
        print(f"Add Vector is : {result}")
        return None

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        result = [float(x - y) for x, y in zip(V1, V2)]
        print(f"Sous Vector is : {result}")
        return None
