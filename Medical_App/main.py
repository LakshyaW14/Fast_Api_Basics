from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal
import json
App = FastAPI()

class Patients(BaseModel):
    id : Annotated[str, Field(..., description="Id of the patient", examples=["P001"])]
    name : Annotated[str, Field(..., description="Name of the patient")]
    city : Annotated[str, Field(..., description="City where the patient is living", examples=["bhopal", "gurgaon"])]
    age : Annotated[int, Field(..., gt=0, lt=120, description="Age of the patient")]
    gender : Annotated[Literal["male", "female", "other"], Field(..., description="Gender of the patient")]
    height : Annotated[float, Field(..., gt=0, description="Height of the patient in mtr")]
    weight : Annotated[float, Field(..., gt=0, description="Weight of the patient in kgs")]


    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi


    @computed_field
    @property
    def verdict(self)-> str:
        if self.bmi < 18.5:
            return "underweight"
        elif self.bmi < 25:
            return "normal"
        elif self.bmi < 30:
            return "normal"
        else:
            return "obese"


# helper function to fetch data from json file 
def load_data():
    with open("Medical_App/patients.json", 'r') as f:
        data = json.load(f)

    return data

# helper function to save new data 
def save_data(data):
    with open("Medical_App/patients.json", 'w') as f:
        json.dump(data, f)


# CRUD -> Retrive endpoints
@App.get("/")
def hello ():
    return { "message" : "patients management system api "}

@App.get("/about")
def about ():
    return { " message" : "A Fully functional api to manage your patients data"}

@App.get("/view")
def view():
    data = load_data()

    return data


# Here "/patient_id" is a route
@ App.get("/patients/{patients_id}")
def view_patients(patients_id: str = Path(..., description="ID of the patients in DB", examples='P001')):
    data = load_data()
    if patients_id in data:
        return data[patients_id]

    raise HTTPException( status_code=404, detail="Patients data not found ")


# Query param ( sort_by and order )
# sort_by with (...) shows it's a required param and order is optional

@ App.get("/sort")
def sort_patients(sort_by :str = Query(..., description="Sort on the basis of height, weight or bmi "), order :str= Query('asc', description=" sort in asc or dsc order ")):
    valid_fields = ["height", "weight", "bmi"]

    if sort_by not in valid_fields:
        raise HTTPException ( status_code=400, detail=f" Invalid fields select from {valid_fields}")

    if order not in ["asc", "desc"]:
        raise HTTPException ( status_code=400, detail=" Invalid order select between asc and desc")

    data = load_data()
    sort_order = True if order == "desc" else False

    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by,0), reverse=sort_order)

    return sorted_data


# CRUD -> create endpoints 

# Request body -> Is the portion of an http request that contain data sent by client to server, typically used in POST and PUT, the server parse the req body and extract the intended info and perform the intended operation
#   
# 1 -> client sents the data
# 2 -> validation through pydantic model
# 3 -> if validated - update/create the new record 

@ App.post("/create")
def create_patients(patient:Patients):      # data is validated with pydantic model coming from req body by -> Patient model
   
    # load existing data ( py dict ) and patient is pydantic object 
    data = load_data()

    # Check if the patient is already exist 
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient already exist")
    
    # if not exist, add the new patient to db
    # First convert the pydantic obj to dict 
    data[patient.id] = patient.model_dump(exclude=["id"])

    # Save into the json file 
    save_data(data)

    return JSONResponse(status_code=201, content={"message" : "Patient created succesfully"})