from Models.pro_db import Project
from fastapi import Depends, HTTPException


def create_project(project , db):
    new_pro = Project(**project.model_dump())       #want to get it
    db.add(new_pro)
    db.commit()
    db.refresh(new_pro)
    return new_pro

def list_pro(db):
    return db.query(Project).all()

def project_by_id(db , pro_id):
    return db.query(Project).filter(Project.project_Id == pro_id).first()

def update_project(project , pro_id , db):
    db_obj= db.query(Project).filter(Project.project_id==pro_id).first()
    get_pro  = project.model_dump(exclude_unset=True)      #want to get it
    for key,value in get_pro.items():
        setattr(db_obj,key,value)       #setatter
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def delete_project(db , pro_id):
    del_pr = db.query(Project).filter(Project.project_id==pro_id).first()
    if not del_pr:
        raise HTTPException(status_code=404,detail="project is not found")
    db.delete(del_pr)
    db.commit()
    return {"message":"Student record is deleted successfully"}