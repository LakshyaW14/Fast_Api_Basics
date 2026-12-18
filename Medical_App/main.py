from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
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


# new pydantic for update endpoint 
# id is passed as a path param, so it's excluded in model

class PatientUpdate(BaseModel):
    name : Annotated[Optional[str], Field(default=None)]
    city : Annotated[Optional[str], Field(default=None)]
    age : Annotated[Optional[int], Field(default=None,gt=0, lt=120) ]
    gender : Annotated[Optional[Literal["male", "female", "other"]], Field(default=None)]
    height : Annotated[Optional[float], Field( gt=0, default=None)]
    weight : Annotated[Optional[float], Field(gt=0, default=None)]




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


# CRUD -> Update endpoint
# 1-> build a new pydantic model
 

@App.put("/edit/{patient_id}")
def update_patient(patient_id : str , patient_update : PatientUpdate):
    data = load_data()

    # Check if patient id exist in db 
    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient id not found")

    # Extract the existing patients data from db 
    existing_patient_info = data[patient_id]

    # update the data in existing_patient_info 
    # adding From patient_update (pydantic model) to existing_patient (dict)
    
    # now convert obj to dict, unset gives only the field that are set by client unless all fields are fetched
    updated_patient_info = patient_update.model_dump(exclude_unset=True)

    # updated_patient_info { "city" : "mumbai", "weight":90} looks like this 

    for key , value in updated_patient_info.items():        # loop on new dict
        existing_patient_info[key] = value                  # updating in older dict 

    # First need to do something for computed fields to update automatically 
    # existing_patient_info -> pydantic object -> updated bmi + verdict 

    existing_patient_info['id'] = patient_id
    Patients_pydantic_obj = Patients(**existing_patient_info)        # no id field

    # -> pydantic obj -> dict 
    existing_patient_info= Patients_pydantic_obj.model_dump(exclude={'id'})

    # add this dict to data
    data[patient_id] = existing_patient_info

    # Save data to db 
    save_data(data)

    return JSONResponse(status_code=200, content={"message" : "patient data updated "})


# CRUD -> Delete endpoint 

@App.delete("/delete/{patient_id}")
def delete_patient(patient_id:str):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail="patient not found")

    del data[patient_id]
    
    save_data(data)

    return JSONResponse(status_code=200, content="Patient data is deleted")