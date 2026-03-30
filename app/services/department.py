from Models.dept_db import Department
from fastapi import Depends, HTTPException


def create_department(department , db):
    new_dep = Department(**department.model_dump())       #want to get it
    db.add(new_dep)
    db.commit()
    db.refresh(new_dep)
    return new_dep

def list_dep(db):
    return db.query(Department).all()

def department_by_id(db , dep_id):
    return db.query(Department).filter(Department.department_id == dep_id).first()

def update_department(department , dep_id , db):
    db_obj= db.query(Department).filter(Department.department_id==dep_id).first()
    get_dep  = department.model_dump(exclude_unset=True)      #want to get it
    for key,value in get_dep.items():
        setattr(db_obj,key,value)       #setatter
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def delete_department(db , dep_id):
    del_de = db.query(Department).filter(Department.department_id==dep_id).first()
    if not del_de:
        raise HTTPException(status_code=404,detail="project is not found")
    db.delete(del_de)
    db.commit()
    return {"message":"Student record is deleted successfully"}