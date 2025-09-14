from pydantic import BaseModel
from typing import List

class Bookuser(BaseModel):
    title: str
    pages: int

class Bookdb(Bookuser):
    id: int
    autor_id: int
    class Config:
        from_attributes = True

class Autoruser(BaseModel):
    name: str

class Autordb(Autoruser):
    id: int
    books: List[Bookdb] = []
    class Config:
        from_attributes = True