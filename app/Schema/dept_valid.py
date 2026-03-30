from pydantic import BaseModel , Field
from typing import Optional

class dep_detail(BaseModel):
    department_id : int = Field(description="department ID")
    department_name : str

class dep_update(BaseModel):
    dep_name : str