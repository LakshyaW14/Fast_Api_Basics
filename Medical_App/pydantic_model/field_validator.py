# field validator -> scenario is hospital provide some special discount to bank employees, differentiated on basis of their banks email not a regular gmail. ( eg hdfc.com, icici.com)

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


def update_patients_name(patient : Patient):
    print(patient.email)

patients_info ={"name" : "aman", "age": 23,"email":"abc@hdfc.com", "height":1.34, "allergies":["pollen", "dust"], "contact":{"personal_email":"abs@gmail.com", "phone":"98784595"}}


Patient1 = Patient(**patients_info)


update_patients_name(Patient1)



