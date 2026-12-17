from fastapi import FastAPI, Path, HTTPException, Query
import json
App = FastAPI()

# helper function to fetch data from json file 
def load_data():
    with open("Medical_App/patients.json", 'r') as f:
        data = json.load(f)

    return data


# Endpoints 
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

@ App.post("/create")
def create_patients():
    pass