from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel
import _sqlite3
import csv
from classes.soldier import Soldier
import func

app = FastAPI()

class Model(BaseModel):
    Personal_number:int
    first_name: str
    last_name :str
    gender :str
    city_of_residence :str
    distance_from_base :int





@app.post("/assignWithCsv")
def get_csv(path_of_csv):
    func.placement(path_of_csv)

#     with open("csv/hayal_300_no_status.csv", mode="r", encoding="utf-8") as file:
#         reader = csv.DictReader(file)
#         for row in reader:
#             return row
        # for row in reader:
        #     print(row)

    # for row in reader:
    #     soldier_obj= Soldier(row["Personal_number"] , row["first_name"] ,row["last_name"] ,row["gender"] ,row[" city_of_residence"] ,row[" distance_from_base"])
    #     soldiers.append(soldier_obj)

@app.get("/space")
def space():
    for









    return reader


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True, access_log=False)