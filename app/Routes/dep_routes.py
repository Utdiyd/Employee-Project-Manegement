from fastapi import APIRouter , Depends , Path
from sqlalchemy.orm import session
from database import get_db
from services.department import create_department , list_dep , department_by_id , update_department , delete_department
from Schema.dept_valid import dep_detail , dep_update

dep_router = APIRouter()

@dep_router.post('/add_new_dep')
def new_dep(department : dep_detail , db : session = Depends(get_db)):
    return create_department(department , db)

@dep_router.get('/listofdep')
def list_all_dep(db : session = Depends(get_db)):
    return list_dep(db)

@dep_router.get('/singledep/{dep_id}')
def single_dep(db : session = Depends(get_db) , dep_id = Path(...)):
    return department_by_id(db , dep_id)

@dep_router.put('/update/{dep_id}')
def update_dep(department : dep_update ,db : session = Depends(get_db) , dep_id = Path(...) ):
    return update_department(department , dep_id , db)
    
@dep_router.delete('/delete/{dep_id}')
def delete_dep(db : session = Depends(get_db) , dep_id = Path(...)):
    return delete_department(db , dep_id)



