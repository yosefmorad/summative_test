import csv

with open("csv/hayal_300_no_status.csv", mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    a =[]
    for row in reader:
        a.append(row)
        print(a)