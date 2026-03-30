from fastapi import APIRouter , Depends , Path
from sqlalchemy.orm import session
from database import get_db
from services.project import create_project , list_pro , project_by_id , update_project , delete_project
from Schema.pro_valid import pro_detail , pro_update

pro_router = APIRouter()

@pro_router.post('/add_new_pro')
def new_pro(project :pro_detail , db : session = Depends(get_db)):
    return create_project(project , db)

@pro_router.get('/listofpro')
def list_all_pro(db : session = Depends(get_db)):
    return list_pro(db)

@pro_router.get('/singlepro/{pro_id}')
def single_pro(db : session = Depends(get_db) , pro_id = Path(...)):
    return project_by_id(db , pro_id)

@pro_router.put('/update/{pro_id}')
def update_pro(project : pro_update ,db : session = Depends(get_db) , pro_id = Path(...) ):
    return update_project(project , pro_id , db)
    
@pro_router.delete('/delete/{pro_id}')
def delete_pro(db : session = Depends(get_db) , pro_id = Path(...)):
    return delete_project(db , pro_id)



