from classes.soldier import Soldier
class Room:

    def __init__(self):
        self.beds = 0
        self.windows = 2
        self.door = 1
        self.num :int|None = None
        self.list_solider = []

    def add_soldier(self  ,soldier:Soldier):
        if self.beds <8:

            self.list_solider.append(soldier)

            self.beds += 1
            return "add soldier"

        return "there is no place"


