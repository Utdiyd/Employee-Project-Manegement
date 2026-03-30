from pydantic import BaseModel , Field

class shi_detail(BaseModel):
    shift_id : int = Field(description="shift ID")
    shift_name : str

class shi_update(BaseModel):
    shi_name : str