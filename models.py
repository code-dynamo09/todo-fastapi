from sqlalchemy import Boolean, Column, String
from database import Base


class TodoModel(Base):
    __tablename__ = "todos"

    id = Column(String(255), primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    description = Column(String(255), nullable=True)
    status = Column(Boolean, nullable=False, default=False)
