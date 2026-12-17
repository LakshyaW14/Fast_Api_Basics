# Field validator -> scenario is hospital provide some special discount to bank employees, differentiated on basis of their banks email not a regular gmail. ( eg hdfc.com, icici.com)
# Two Use cases - DV and transformation
# Field validator ->  only did Data Validation on one single field       

from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name : str
    age : int
    email : EmailStr
    height : float
    married : Optional[bool] = None
    allergies : List[str]
    contact : Dict[str, str]

    # a method with new decorator 
    # Field validator is  a class method 

    @ field_validator('email')
    @classmethod
    def email_validator(cls , value):       # Class instance and value 
        
        valid_domains = ["hdfc.com", "icici.com"]
        # Abc@gmail.com  split it into abc and gmail.com 
        domain_name = value.split("@")[-1]

        if domain_name not in valid_domains:
            raise ValueError("Not a valid domain")
        return value

    # Transformation
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    
# Field validator operate in two mode 1. before mode 2. after mode 
# by default mode is after -> you get the value after the type coercion , also similar to before mode 
    # Example
    @ field_validator("age", mode="after")
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:                     
            return value
        else:
            raise ValueError("age must be between 1 to 100")

# age in "23" format so before mode give val before the type coercion i.e. str of 23 -> value error
# if it's in after mode it gives 23 as int after the type coercion which is valid



def update_patients_name(patient : Patient):
    print(patient.email)
    print(patient.name)
    print(patient.age)

patients_info ={"name" : "aman", "age": '23',"email":"abc@hdfc.com", "height":1.34, "allergies":["pollen", "dust"], "contact":{"personal_email":"abs@gmail.com", "phone":"98784595"}}


Patient1 = Patient(**patients_info)     # validation -> type coercion


update_patients_name(Patient1)



