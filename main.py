from fastapi import FastAPI

app = FastAPI(title="Employee Management System")


@app.get("/")
def welcome():
    return {"message": "Welcome to the Employee Management System!"}
