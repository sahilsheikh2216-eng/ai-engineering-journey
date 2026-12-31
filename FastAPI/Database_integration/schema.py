from pydantic import BaseModel , EmailStr
from typing import Optional

class EmployeeBase(BaseModel):
    name:str
    email:EmailStr
    
class EmployeeCreate(EmployeeBase):
    email:Optional[EmailStr]

class Employeeupdate(EmployeeBase):
    pass

class EmployeeOut(EmployeeBase):
    id:int
 
    model_config = ConfigDict(from_attributes=True)


#in older version of the pydantc we use this to let the direct output accepted   
# class config:
 #orm_mode = True