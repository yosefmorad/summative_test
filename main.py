
import uvicorn
from pydantic import BaseModel
import _sqlite3
import csv
from classes.Residence import Residence
import func
from fastapi import FastAPI
import sqlite3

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
    return Residence.present


@app.get("/waitingList")
def waiting_list():
    return Residence.not_present

@app.get("/search,{name}")
def search(name):
    temp =  func.load_lines("csv/hayal_300_no_status.csv")
    for i in temp:
        if i.first_name == name:
            return i
    return " not found"



app = FastAPI()

# שם הקובץ של SQLite
DB_PATH = "school.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

@app.get("/initializeScheme")
def db():
    conn = get_connection()


    conn.row_factory = sqlite3.Row
    cur = conn.cursor()



    cur.execute("create dable army ")

    rows = cur.fetchall()

    conn.close()













if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True, access_log=False)