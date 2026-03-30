from database import Base
from sqlalchemy import Column , Integer , String , ForeignKey

class Employee(Base):
    __tablename__ = 'employee'
    employee_Id = Column(Integer , primary_key=True)
    employee_name = Column(String , nullable= False)
    employee_location = Column(String , nullable=False)
    project_id = Column(Integer , ForeignKey("project.project_id") )  # Foreign key
