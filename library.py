from fastapi import FastAPI, HTTPException, Depends, Request, Form
from sqlalchemy.orm import Session
from database import crud, model, scammers
from database.settings import SessionLocal, engine
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
model.Base.metadata.create_all(bind = engine)

def getsession():
    session = SessionLocal()
    try:
        yield session
    
    finally:
        session.close()
        
templates = Jinja2Templates(directory = 'templates')

app = FastAPI()
app.mount('/static',StaticFiles(directory = 'static'), name = 'static')

@app.get('/')
def startpage(request: Request, session: Session = Depends(getsession)):

    autors = crud.allaut(session)

    return templates.TemplateResponse('autors.html',{'request': request, 'autors': autors})

@app.get('/newautor')
def newautor(request: Request):
    return templates.TemplateResponse('newautor.html', {'request': request})

@app.post('/newautor')
def addautor(request: Request, name = Form(...), session: Session = Depends(getsession)):
    r = scammers.Autoruser(name = name)
    crud.createautor(session = session, newautor = r)
    autors = crud.allaut(session)
    return templates.TemplateResponse('autors.html',{'request': request, 'autors': autors})

@app.get('/getallbooks')
def ab(request: Request, session: Session = Depends(getsession)):
    books = crud.allbooks(session)

    return templates.TemplateResponse('books.html',{'request': request, 'books': books})

@app.get('/cbook/{id}')
def cbook(request: Request, id: int):
    return templates.TemplateResponse('createbook.html',{'request': request, 'id': id})

@app.post('/book/{id}')
def abook(request: Request, id: int, booktitle: str = Form(...), pages: int = Form(...), session: Session = Depends(getsession)):
    book = scammers.Bookuser(title = booktitle, pages = pages)
    crud.createbook(session, book, id)
    books = crud.allbooks(session)

    return templates.TemplateResponse('books.html',{'request': request, 'books': books})

@app.post('/delbook/{id}')
def delbook(request: Request, id: int, session: Session = Depends(getsession)):
    crud.deletebook(session, id)
    books = crud.allbooks(session)

    return templates.TemplateResponse('books.html',{'request': request, 'books': books})

@app.post('/delautor/{id}')
def delbook(request: Request, id: int, session: Session = Depends(getsession)):
    crud.deleteautor(session, id)
    allautor = crud.allaut(session)

    return templates.TemplateResponse('autors.html',{'request': request, 'autors': allautor})
