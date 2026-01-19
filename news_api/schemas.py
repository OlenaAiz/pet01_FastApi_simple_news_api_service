from pydantic import BaseModel

class NewsCreate(BaseModel):
    title: str
    category: str

class NewsResponse(NewsCreate):
    id: int
