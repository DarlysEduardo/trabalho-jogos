def main():
    print("Hello from codespaces-blank!")


if __name__ == "__main__":
    main()

# main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI

import models                         # importa os modelos p/ registrá-los no Base
from database import Base, engine

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)   # cria as tabelas no Supabase
    yield                                    # (executa uma vez, ao iniciar)

app = FastAPI(lifespan=lifespan)

# main.py
from fastapi import Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

# serve a pasta static/ (CSS, imagens) na URL /static
app.mount('/static', StaticFiles(directory='static'), name='static')

# aponta para a pasta com os arquivos .html
templates = Jinja2Templates(directory='templates')

# main.py

from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import select
from sqlalchemy.orm import Session

import models
from database import Base, engine, get_session


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)   # cria as tabelas
    yield


app = FastAPI(lifespan=lifespan)

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


# Página inicial → Catálogo de Games
@app.get("/")
def home():
    return RedirectResponse(url="/jogos")

# main.py (continuação)

# READ — lista todos os jogos
@app.get("/jogos")
def listar(request: Request, session: Session = Depends(get_session)):
    jogos = session.scalars(select(models.Jogo)).all()

    return templates.TemplateResponse(
        request,
        "lista.html",
        {
            "jogos": jogos
        }
    )


# CREATE — formulário vazio
@app.get("/jogos/novo")
def form_novo(request: Request, session: Session = Depends(get_session)):
    return templates.TemplateResponse(
        request,
        "form.html",
        {
            "jogo": None
        }
    )


# CREATE — grava no banco
@app.post("/jogos")
def criar(
    titulo: str = Form(...),
    desenvolvedora: str = Form(...),
    ano: int = Form(...),
    genero: str = Form(...),
    plataforma: str = Form(...),
    nota: float = Form(0),
    jogado: bool = Form(False),
    session: Session = Depends(get_session),
):
    jogo = models.Jogo(
        titulo=titulo,
        desenvolvedora=desenvolvedora,
        ano=ano,
        genero=genero,
        plataforma=plataforma,
        nota=nota,
        jogado=jogado,
    )

    session.add(jogo)
    session.commit()

    return RedirectResponse(url="/jogos", status_code=303)

# main.py (continuação)

# UPDATE — formulário preenchido
@app.get('/jogos/{jogo_id}/editar')
def form_editar(
    jogo_id: int,
    request: Request,
    session: Session = Depends(get_session)
):
    jogo = session.get(models.Jogo, jogo_id)

    return templates.TemplateResponse(
        request,
        'form.html',
        {
            'jogo': jogo
        }
    )


# UPDATE — salva as alterações
@app.post('/jogos/{jogo_id}/editar')
def atualizar(
    jogo_id: int,
    titulo: str = Form(...),
    desenvolvedora: str = Form(...),
    ano: int = Form(...),
    genero: str = Form(...),
    plataforma: str = Form(...),
    nota: float = Form(0),
    jogado: bool = Form(False),
    session: Session = Depends(get_session),
):
    jogo = session.get(models.Jogo, jogo_id)

    jogo.titulo = titulo
    jogo.desenvolvedora = desenvolvedora
    jogo.ano = ano
    jogo.genero = genero
    jogo.plataforma = plataforma
    jogo.nota = nota
    jogo.jogado = jogado

    session.commit()

    return RedirectResponse(url='/jogos', status_code=303)


# DELETE — remove do banco
@app.post('/jogos/{jogo_id}/excluir')
def excluir(
    jogo_id: int,
    session: Session = Depends(get_session)
):
    jogo = session.get(models.Jogo, jogo_id)

    session.delete(jogo)
    session.commit()

    return RedirectResponse(url='/jogos', status_code=303)

# main.py (trechos ajustados)

# CREATE — formulário vazio
@app.get('/jogos/novo')
def form_novo(request: Request, session: Session = Depends(get_session)):
    generos = session.scalars(select(models.Genero)).all()

    return templates.TemplateResponse(
        request,
        'form.html',
        {
            'jogo': None,
            'generos': generos
        }
    )


# CREATE — grava no banco
@app.post('/jogos')
def criar(
    titulo: str = Form(...),
    desenvolvedora: str = Form(...),
    ano: int = Form(...),
    plataforma: str = Form(...),
    genero_id: int = Form(...),
    nota: float = Form(0),
    jogado: bool = Form(False),
    session: Session = Depends(get_session),
):
    jogo = models.Jogo(
        titulo=titulo,
        desenvolvedora=desenvolvedora,
        ano=ano,
        plataforma=plataforma,
        genero_id=genero_id,
        nota=nota,
        jogado=jogado,
    )

    session.add(jogo)
    session.commit()

    return RedirectResponse(url='/jogos', status_code=303)

# main.py (trechos ajustados)

# UPDATE — formulário preenchido
@app.get('/jogos/{jogo_id}/editar')
def form_editar(
    jogo_id: int,
    request: Request,
    session: Session = Depends(get_session)
):
    jogo = session.get(models.Jogo, jogo_id)
    generos = session.scalars(select(models.Genero)).all()

    return templates.TemplateResponse(
        request,
        'form.html',
        {
            'jogo': jogo,
            'generos': generos
        }
    )


# UPDATE — salva as alterações
@app.post('/jogos/{jogo_id}/editar')
def atualizar(
    jogo_id: int,
    titulo: str = Form(...),
    desenvolvedora: str = Form(...),
    ano: int = Form(...),
    plataforma: str = Form(...),
    genero_id: int = Form(...),
    nota: float = Form(0),
    jogado: bool = Form(False),
    session: Session = Depends(get_session),
):
    jogo = session.get(models.Jogo, jogo_id)

    jogo.titulo = titulo
    jogo.desenvolvedora = desenvolvedora
    jogo.ano = ano
    jogo.plataforma = plataforma
    jogo.genero_id = genero_id
    jogo.nota = nota
    jogo.jogado = jogado

    session.commit()

    return RedirectResponse(url='/jogos', status_code=303)

INSERT INTO generos (nome) VALUES
('Ação'), ('Aventura'), ('RPG'), ('FPS'), ('TPS'), ('Estratégia'), ('Simulação'), ('Corrida'), ('Esporte'), ('Luta'), ('Terror'), ('Sobrevivência'), ('Plataforma'), ('Puzzle'), ('Mundo Aberto'), ('Battle Royale'), ('MOBA'), ('MMORPG'), ('Sandbox'), ('Indie');