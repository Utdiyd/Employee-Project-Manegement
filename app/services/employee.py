from Models.Emp_db import Employee
from fastapi import Depends, HTTPException


def create_employee(employee , db):
    new_emp = Employee(**employee.model_dump())       #want to get it
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return new_emp

def list_emp(db):
    return db.query(Employee).all()

def employee_by_id(db , emp_id):
    return db.query(Employee).filter(Employee.employee_Id == emp_id).first()

def update_employee(employee , emp_id , db):
    db_obj= db.query(Employee).filter(Employee.employee_Id==emp_id).first()
    get_emp  = employee.model_dump(exclude_unset=True)      #want to get it
    for key,value in get_emp.items():
        setattr(db_obj,key,value)       #setatter
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def delete_employee(db , emp_id):
    del_em= db.query(Employee).filter(Employee.employee_Id==emp_id).first()
    db.delete(del_em)
    db.commit()
    return {"message":"Student record is deleted successfully"}