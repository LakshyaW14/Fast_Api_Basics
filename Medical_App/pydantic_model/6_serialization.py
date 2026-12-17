# serialization how we can export pydantic model object as dict 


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


# Exporting 

patient1.model_dump()
patient1.model_dump_json()  #-> str

patient1.model_dump(include=["name", "age"])

patient1.model_dump(exclude=["name"])
patient1.model_dump(exclude= {"address" :"state"})
patient1.model_dump(exclude= {"address" :["state", "pin"]})

patient1.model_dump(exclude_unset=True)
# unset value (or default val) cant export for patient dict 


