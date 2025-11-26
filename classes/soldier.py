class Soldier:
    def __init__(self ,Personal_number ,first_name ,last_name ,gender , city_of_residence ,distance_from_base):
        self.Personal_number= Personal_number
        self.first_name = first_name
        self.last_name = last_name
        self.gender = gender
        self.city_of_residence = city_of_residence
        self.distance_from_base = distance_from_base

        self.placement:bool = False
        self.residence:str|None = None
        self.room_num:int| None = None


