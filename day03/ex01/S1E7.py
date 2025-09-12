from S1E9 import Character


class Baratheon(Character):
    """Representing the Baratheon family."""
    def __init__(self, first_name, is_alive=True):
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"

    def __str__(self):
        return (
            f"Vector: ('{self.family_name}', "
            f"'{self.eyes}', "
            f"'{self.hairs}')"
        )

    def __repr__(self):
        return self.__str__()


class Lannister(Character):
    """Representing the Lannister family."""
    def __init__(self, first_name, is_alive=True):
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def __str__(self):
        return (
            f"Vector: ('{self.family_name}', "
            f"'{self.eyes}', "
            f"'{self.hairs}')"
        )

    def __repr__(self):
        return self.__str__()

    # decorator
    @classmethod
    def create_lannister(classs, first_name, is_alive=True):
        return classs(first_name, is_alive)
