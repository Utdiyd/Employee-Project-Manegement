from fastapi import FastAPI
from Routes.emp_routs import emp_router
from Routes.pro_routes import pro_router
from Routes.dep_routes import dep_router
from database import Base,engine

Base.metadata.create_all(bind=engine)
app = FastAPI()

app.include_router(emp_router , prefix='/employees')
app.include_router(pro_router , prefix='/project')
app.include_router(dep_router , prefix='/department')