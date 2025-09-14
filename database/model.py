from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database.settings import Base

class Autor(Base):
    id = Column(Integer, primary_key = True)
    name = Column(String)
    __tablename__ = 'authors'
    books =  relationship('Book', back_populates = 'autor')

class Book(Base):
    id = Column(Integer, primary_key = True)
    title = Column(String)
    __tablename__ = 'books'
    pages = Column(Integer)
    autor_id = Column(Integer, ForeignKey('authors.id'))
    autor = relationship(Autor, back_populates = 'books')
