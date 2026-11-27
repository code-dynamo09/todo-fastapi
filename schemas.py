

from pydantic import BaseModel
from typing import Optional

class TodoCreateModel(BaseModel):
    id: str
    title: str
    description: Optional[str] = None
    status: bool = False


class TodoUpdateModel(BaseModel):
    title: Optional[str]
    description: Optional[str]
    status: Optional[bool]


class TodoResponse(BaseModel):
    id: str
    title: str
    description: Optional[str]
    status: bool

    class Config:
        from_attributes = True