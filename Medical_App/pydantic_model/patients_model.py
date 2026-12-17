from pydantic import BaseModel, EmailStr, AnyUrl
from typing import List, Dict, Optional

class Patient(BaseModel):

    # By default all the fields are *Required
    name : str          # Type validation 
    age : int
    email : EmailStr    # Data validation 
    linkedin_url : AnyUrl 
    height : float
    married : bool = False
    allergies : Optional[ List[str]] = None           # For two level validation, we use List instead of list  
    contact : Dict[str, str]                            # with List[str] it validates that a ( list contains str )  both validate at once 

# Raw data
patients_info ={"name" : "aman", "age": 23,"email":"abc@gmail.com", "linkedin_url" : "http://linkedin.com", "height":1.34, "allergies":["pollen", "dust"], "contact":{"email":"abs@gmail.com", "phone":"98784595"}}

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("inserted")

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.linkedin_url)
    print(patient.married)
    print("Updated")

# pydantic object 
patient1 = Patient(**patients_info)     # Unpack dictionary

(update_patient_data(patient1))

