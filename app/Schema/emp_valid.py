from pydantic import BaseModel , Field
from typing import Optional

class emp_detail(BaseModel):
    #emp_id : int  =Field(..., Primary_key = True , description="Employee ID")
    employee_name : str  = Field(..., min_length= 3 , max_length=100 , description="Employee name" )
    employee_location : str  = Field( description='Employee Location')
    project_id : Optional[int]   = Field(description="Project ID")

class emp_update(BaseModel):
    emp_name : str

class DeleteResponse(BaseModel):
    message:str