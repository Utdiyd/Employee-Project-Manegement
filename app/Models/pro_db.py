from database import Base
from sqlalchemy import Column , Integer , String , ForeignKey

class Project(Base):
    __tablename__ = 'project'
    project_id = Column(Integer , primary_key= True) 
    project_name = Column(String , nullable=False)
