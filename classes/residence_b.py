# from Main_residences import Main
# from room import Room
class ResidenceB:

    @staticmethod
    def rooms():
        rooms = [Room() for room in range(10)]
        return rooms

    @staticmethod
    def total_beds():
        return 80

    @staticmethod
    def list_of_soldiers_present():
        present = []
        return present

    @staticmethod
    def free_space():
        if len(ResidenceB.list_of_soldiers_present()) < ResidenceB.total_beds():
            return True
        return False


