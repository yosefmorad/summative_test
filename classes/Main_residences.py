from abc import ABC ,abstractmethod

class Main(ABC):
    def __init__(self):
        self.window = 2
        self.door = 1
    @abstractmethod
    def rooms(self):
        pass
    @abstractmethod
    def total_beds(self):
        pass







    # def __init__(self):
    #     self.rooms = [Room() for room in  range(10)]


