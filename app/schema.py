from pydantic import BaseModel
from datetime import date

class task(BaseModel):
    title : str
    description : str
    priority : str