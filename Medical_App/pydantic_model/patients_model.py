from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    # By default all the fields are *Required
    # Type validation 

    # name : str = Field(max_length=50)
    
    # Attached metadata with annotated and field combination 
    name : Annotated[str, Field(max_length=50, title="name of the patients", description="Give the name of the patients in less than 50 char", examples=["aman", "raj"])]

    age : int = Field(gt= 0 , lt=120)
    email : EmailStr    # Data validation 
    linkedin_url : AnyUrl 

    # height : float
    # Data Validation with specific constraints
    # Strict avoid type conversion override
    height : Annotated[float, Field(gt = 0, strict=True)]

    # married : bool = False
    married : Annotated[bool, Field( default=None, description="is the patient married or not ")]
    # Custom DV, metadata, default val

    # allergies : Optional[ List[str]] = None    
    allergies : Annotated[Optional[ List[str]], Field(default= None ,max_length=5) ]
    contact : Dict[str, str]              



# For two level validation, we use List instead of list  
 # with List[str] it validates that a ( list contains str )  both validate at once 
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

