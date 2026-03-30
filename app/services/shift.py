from Models.shift_db import Shift
from fastapi import Depends, HTTPException


def create_shift(shift , db):
    new_shi = Shift(**shift.model_dump())       #want to get it
    db.add(new_shi)
    db.commit()
    db.refresh(new_shi)
    return new_shi

def list_shi(db):
    return db.query(Shift).all()

def shift_by_id(db , shi_id):
    return db.query(Shift).filter(Shift.shift_id == shi_id).first()

def update_shift(shift , shi_id , db):
    db_obj= db.query(Shift).filter(Shift.shift_id==shi_id).first()
    get_shi  = Shift.model_dump(exclude_unset=True)      #want to get it
    for key,value in get_shi.items():
        setattr(db_obj,key,value)       #setatter
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def delete_shift(db , shi_id):
    del_sh = db.query(Shift).filter(Shift.shift_id==shi_id).first()
    if not del_sh:
        raise HTTPException(status_code=404,detail="project is not found")
    db.delete(del_sh)
    db.commit()
    return {"message":"Student record is deleted successfully"}