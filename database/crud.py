from sqlalchemy.orm import Session
from database import model, scammers

def allaut(session: Session):
    autors = session.query(model.Autor).all()
    return autors

def selectautos(session: Session, id: int):
    autor = session.query(model.Autor).filter(model.Autor.id == id).first()
    return autor

def createautor(session: Session, newautor: scammers.Autoruser):
    autor = model.Autor(name = newautor.name)
    session.add(autor)
    session.commit()
    session.refresh(autor)
    return autor

def allbooks(session: Session):
    books = session.query(model.Book).all()
    return books

def selectautors(session: Session, id: int):
    autor = session.query(model.Book).filter(model.Book.autor_id == id).all()
    return autor

def createbook(session: Session, newbook: scammers.Bookuser, idautor: int):
    book = model.Book(title = newbook.title, pages = newbook.pages, autor_id = idautor)
    session.add(book)
    session.commit()
    session.refresh(book)
    return book

def deleteautor(session: Session, id: int):
    a = session.query(model.Autor).filter(model.Autor.id == id).first()
    session.delete(a)
    session.commit()
    return {'message':f'Autor {a} was deleted'}

def deletebook(session: Session, id: int):
    a = session.query(model.Book).filter(model.Book.id == id).first()
    session.delete(a)
    session.commit()
    return {'message':f'Book {a} was deleted'}
