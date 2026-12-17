from pydantic import BaseModel
from typing import List, Dict

class Patient(BaseModel):
    name : str          # Type validation 
    age : int
    height : float
    married : bool
    allergies : List[str]   # For two level validation, we use List instead of list  
    contact : Dict[str, str]    # with List[str] it validates that a ( list contains str )  both validate at once 

# Raw data
patients_info ={"name" : "aman", "age": 23, "height":1.34, "married":True, "allergies":["pollen", "dust"], "contact":{"email":"abs@gmail.com", "phone":"98784595"}}

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("inserted")

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("Updated")

# pydantic object 
patient1 = Patient(**patients_info)     # Unpack dictionary

(update_patient_data(patient1))

