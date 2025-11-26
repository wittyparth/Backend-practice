from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Note(BaseModel):
    user_id : int
    title : str
    content : str
    url : Optional[str] = None
    created_at : datetime

class Tag(BaseModel):
    name : str
    created_at : datetime

class Relation(BaseModel):
    relation : str
    target_id : int
    created_at : datetime
