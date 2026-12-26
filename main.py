from fastapi import FastAPI

from config.database import Base, engine
from routers.employee_router import router as employee_router

# Importing the router loads the employee model before table creation.
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee Management System")
app.include_router(employee_router)


@app.get("/")
def welcome():
    return {"message": "Welcome to the Employee Management System!"}
