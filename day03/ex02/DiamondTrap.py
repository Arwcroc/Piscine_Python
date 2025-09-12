from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """King class inheriting traits from Baratheon and Lannister"""
    def __init__(self, first_name, is_alive=True):
        super().__init__(first_name, is_alive)
        self.eyes = getattr(self, 'eyes', 'brown')
        self.hairs = getattr(self, 'hairs', 'dark')

    @property
    def eyes(self):
        return self.__dict__['eyes']

    @eyes.setter
    def eyes(self, value):
        self.__dict__['eyes'] = value

    def set_eyes(self, value):
        self.eyes = value

    def get_eyes(self):
        return self.eyes

    @property
    def hairs(self):
        return self.__dict__['hairs']

    @hairs.setter
    def hairs(self, value):
        self.__dict__['hairs'] = value

    def set_hairs(self, value):
        self.hairs = value

    def get_hairs(self):
        return self.hairs
