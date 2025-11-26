from classes.soldier import Soldier
from room import Room
class Residence:
    present = []
    not_present = []
    obj_rooms = [Room() for room in range(10)]

    @staticmethod
    def rooms():

        for i , room in enumerate(Residence.obj_rooms):
            room.num = i +1
            print(room.num)


    @staticmethod
    def list_of_soldiers_present():
        name_soldiers = []
        for r in Residence.obj_rooms:
            name_soldiers.append(r.list_solider())
        return name_soldiers

    @staticmethod
    def free_space():
        if len( Residence.list_of_soldiers_present()) < 80:
            return True
        return False



