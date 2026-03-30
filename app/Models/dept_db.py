from database import Base
from sqlalchemy import Column , Integer , String , ForeignKey

class Department(Base):
    __tablename__ = 'department'
    department_id = Column(Integer , primary_key=True)
    department_name = Column(String , nullable= False)
    