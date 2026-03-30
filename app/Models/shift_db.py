from database import Base
from sqlalchemy import Column , Integer , String 

class Shift(Base):
    __tablename__ = 'shift'
    shift_id = Column(Integer , primary_key= True) 
    shift_name = Column(String , nullable=False)
