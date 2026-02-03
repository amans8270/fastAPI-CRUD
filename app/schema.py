from pydantic import BaseModel

class postCreate(BaseModel):
    title:str
    description:str
