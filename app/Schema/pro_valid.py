from pydantic import BaseModel , Field
from typing import Optional

class pro_detail(BaseModel):
    project_id : int = Field(description="Project ID")
    project_name : str

class pro_update(BaseModel):
    pro_name : str