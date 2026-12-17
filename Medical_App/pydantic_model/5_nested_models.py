# nested model -> when we use one pydantic model as a field in another pydantic model 

from pydantic import BaseModel

class Address(BaseModel):
    city : str
    state : str
    pin : str

class Patient(BaseModel):
    name : str
    gender : str
    age : int
    address : Address
    # address: "house no 2, sec 54, bhopal, mp, 462001"
    # if we want bhopal from address field , here we can make a model address and use as a field in patients model 

address_dict = { "city":"bhopal", "state":"mp", "pin": "462001"}

# pydantic object 
address1 = Address(**address_dict)

patient_dict = {"name":"lash", "gender":"male", "age":34, "address": address1}

# pydantic object 
patient1 = Patient(**patient_dict)

print(patient1)
print(patient1.name)
print(patient1.address.city)
print(patient1.address.pin)


# Better organization of related data ( e.g vitals, insurance, address)

# Reuseability : use vitals in different models ( e.g. patient, medicalrecord)

# Readability : easier for devs and api consumer to understand 

# Validation : Nested models are validated automatically - no extra work to be done 
