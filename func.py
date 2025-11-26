import csv
from classes.soldier import Soldier
# from classes.Residence_a import Residence
# from classes.residence_b import ResidenceB

def load_lines(path: str):


    lines = []

    file = open(path, "r", encoding="utf-8")
    reader = csv.DictReader(file)
    for line in reader:

        lines.append(line)
    file.close()

    return lines
print(load_lines("csv/hayal_300_no_status.csv"))

def placement(path):
    placement = []
    waiting_list = []
    soldiers = []
    text = load_lines(path)
    print(len(text))

    a= 0
    for row in text:


        obj = Soldier(row['Personal number'], row['first name'], row['last name'], row['gender'],row['city of residence'], row['distance from base'])

        soldiers.append(obj)
        print(len(soldiers))

    most_far = soldiers[0].distance_from_base
    for s in soldiers:
        if s.distance_from_base > most_far:
            placement.append(s)

            print(s.first_name)
        # a = Residence
        # if a.free_space():
        #     a.list_of_soldiers_present().append(obj)
        #     obj.placement = True
        #     obj.residence = "a"
        #     obj.room_num =
        #     num_sol +=1
        #     # return a.list_of_soldiers_present()



        # elif ResidenceB.free_space():
        #     ResidenceB.list_of_soldiers_present().append(obj)
        #     num_sol +=1
        #
        #
        # else:
        #     waiting_list.append(obj)
        #     for s in waiting_list:
        #         print(f" נשאר {s.first_name}")

        # soldiers.append(obj)
        # return soldiers




print(placement("csv/hayal_300_no_status.csv"))









