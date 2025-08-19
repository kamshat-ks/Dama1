from sqlalchemy import (Column, Integer, String, Boolean, DateTime, ForeignKey)
from sqlalchemy.orm import relationship
from sqlalchemy.testing.config import requirements
from database import Base

#Создаем модель user
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(25), nullable=False)
    password = Column(String)
    notes = relationship('Note', back_populates="owner")

#Создаем модель Note
class Note(Base):
    __tablename__ ="notes"
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String)
    content = Column(String)
    owner_id = Column(Integer, ForeignKey('users.id'))
    owner = relationship("User", back_populates="notes")