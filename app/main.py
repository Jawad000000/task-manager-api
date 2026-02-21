from fastapi import FastAPI
from pydantic import BaseModel,Field
from .router import task
from . import database,models
import psycopg
from psycopg import rows
import time
from .database import engine

models.Base.metadata.create_all(bind=engine)

app=FastAPI()

while True:
    try:
        conn=psycopg.connect(host="localhost", dbname="proj", user="postgres",
                            password="please1234", row_factory=rows.dict_row)
        cursor = conn.cursor()
        print("Database connection was succesfull!")
        break
    except Exception as error:
        print("Connection to database failed")
        print("Error: ", error)
        time.sleep(2)

app.include_router(task.router)

@app.get("/")
def root():
    return {"message":"Hello World"}