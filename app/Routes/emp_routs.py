from fastapi import APIRouter , Depends , Path
from sqlalchemy.orm import session
from database import get_db
from services.employee import create_employee , list_emp , employee_by_id , update_employee , delete_employee
from Schema.emp_valid import DeleteResponse, emp_detail , emp_update

emp_router = APIRouter()

@emp_router.post('/add_new_emp')
def new_emp(employee : emp_detail , db : session = Depends(get_db)):
    return create_employee(employee , db)

@emp_router.get('/listOfEmp')
def list_all_emp(db : session = Depends(get_db)):
    return list_emp(db)

@emp_router.get('/singleEmp/{emp_id}')
def single_emp(db : session = Depends(get_db) , emp_id = Path(...)):
    return employee_by_id(db , emp_id)

@emp_router.put('/update/{emp_id}')
def update_emp(employee : emp_update ,db : session = Depends(get_db) , emp_id = Path(...) ):
    return update_employee(employee , emp_id , db)
    
@emp_router.delete('/delete/{emp_id}',response_model=DeleteResponse)
def delete_emp(db : session = Depends(get_db) , emp_id = Path(...)):
    return delete_employee(db , emp_id)

