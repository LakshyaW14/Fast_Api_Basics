from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict, Optional

# computed fields -> When a field is computed from pre existing field
class Patient(BaseModel):

    name : str
    age : int
    email : EmailStr
    height : float
    weight : float
# BMI is computed field
    married : Optional[bool] = None
    allergies : List[str]
    contact : Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2), 2)
        return bmi







def update_patients_name(patient : Patient):
    print(patient.email)
    print(patient.name)
    print(patient.age)
    print("BMI", patient.bmi)


patients_info ={"name" : "aman", "age": '69',"email":"abc@hdfc.com", "height":1.34, "weight": "60" ,"allergies":["pollen", "dust"], "contact":{"personal_email":"abs@gmail.com", "emergency":"98784595"}}

patient1 = Patient(**patients_info)# validation 

update_patients_name(patient1)