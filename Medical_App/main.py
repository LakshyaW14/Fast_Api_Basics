from fastapi import FastAPI, Path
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
def view_patients(patients_id: str = Path(..., description="ID of the patients in DB", example='P001')):
    data = load_data()
    if patients_id in data:
        return data[patients_id]
    else:
        return {"error": "patients not found"}