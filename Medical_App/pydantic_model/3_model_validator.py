from pydantic import BaseModel, EmailStr, model_validator
from typing import List, Dict, Optional


class Patient(BaseModel):

    name : str
    age : int
    email : EmailStr
    height : float
    married : Optional[bool] = None
    allergies : List[str]
    contact : Dict[str, str]


# condition -> if a patients is above 60 age, they must a emergency contact details in contact to create a patients . In this case two fields need to be validated age and contact

    @model_validator(mode = "after")
    # after mode use instance method 
    def validate_emergency_contact(self):
        if self.age > 60 and "emergency" not in self.contact:
            raise ValueError("patients older than 60 must have an emergency contact ")
        return self


def update_patients_name(patient : Patient):
    print(patient.email)
    print(patient.name)
    print(patient.age)


patients_info ={"name" : "aman", "age": '69',"email":"abc@hdfc.com", "height":1.34, "allergies":["pollen", "dust"], "contact":{"personal_email":"abs@gmail.com", "emergency":"98784595"}}

patient1 = Patient(**patients_info)# validation 

update_patients_name(patient1)