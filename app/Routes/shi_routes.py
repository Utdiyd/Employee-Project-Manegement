from fastapi import APIRouter , Depends , Path
from sqlalchemy.orm import session
from database import get_db
from services.shift import create_shift , list_shi , shift_by_id , update_shift , delete_shift
from Schema.shift_valid import shi_detail , shi_update

shi_router = APIRouter()

@shi_router.post('/add_new_shi')
def new_shi(shift :shi_detail , db : session = Depends(get_db)):
    return create_shift(shift , db)

@shi_router.get('/listofshi')
def list_all_shi(db : session = Depends(get_db)):
    return list_shi(db)

@shi_router.get('/singleshi/{shi_id}')
def single_shi(db : session = Depends(get_db) , shi_id = Path(...)):
    return shift_by_id(db , shi_id)

@shi_router.put('/update/{shi_id}')
def update_shi(shift : shi_update ,db : session = Depends(get_db) , shi_id = Path(...) ):
    return update_shift(shift , shi_id , db)
    
@shi_router.delete('/delete/{shi_id}')
def delete_shi(db : session = Depends(get_db) , shi_id = Path(...)):
    return delete_shift(db , shi_id)