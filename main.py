from fastapi import FastAPI
from pydantic import BaseModel
from typing import List,Any

app = FastAPI()

class Tea(BaseModel):
    id: int
    name: str
    origin: str
 
class TeaList(BaseModel):
    teas:List[Tea] | List[Any]

teas: List[Tea]=[]

@app.get("/")
def read_root():
    return {"message" : " welcome to Tea Store"}


@app.get("/teas",response_model=TeaList)
def get_teas()->TeaList:
    print(teas)
    return TeaList(teas=teas)

@app.post("/teas")
def add_tea(tea: Tea):
    teas.append(tea)
    print(teas)
    return {"message" : "tea is added now!"}

@app.put("/teas/{tea_id}")
def update_tea(tea_id: int, updated_tea: Tea):
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            teas[index]=updated_tea
            return updated_tea
    return {"error": "Tea not found!"}     

@app.delete("/teas/{tea_id}")
def delete_tea(tea_id: int):
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            deleted_tea = teas.pop(index)
            return deleted_tea
    return {"error" : "Tea not found!"}



   

