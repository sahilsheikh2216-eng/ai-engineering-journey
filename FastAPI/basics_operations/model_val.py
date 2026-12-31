from pydantic import Basemodel , Field
from typing import Optional
class Employee(Basemodel):
    id:int = Field(..., gt=0 , title = "employee ID")
    name:str = Field(..., min_length=3, max_length=30)
    department:str = Field(..., min_length=3, max_length=30)
    age: Optional[int] = Field(default=None) 

