# models.py

from sqlalchemy.orm import Mapped, mapped_column
from database import Base

class Jogo(Base):
    __tablename__ = "jogos"

    id: Mapped[int] = mapped_column(primary_key=True)   # chave primária
    titulo: Mapped[str]                                 # obrigatório
    desenvolvedora: Mapped[str]
    ano: Mapped[int]
    genero: Mapped[str]                                 # por enquanto, texto
    plataforma: Mapped[str]
    nota: Mapped[float] = mapped_column(default=0)      # 0 a 10
    jogado: Mapped[bool] = mapped_column(default=False)

# models.py

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class Genero(Base):
    __tablename__ = "generos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]

    jogos: Mapped[list["Jogo"]] = relationship(back_populates="genero")


class Jogo(Base):
    __tablename__ = "jogos"

    id: Mapped[int] = mapped_column(primary_key=True)

    titulo: Mapped[str]
    desenvolvedora: Mapped[str]
    ano: Mapped[int]
    plataforma: Mapped[str]

    nota: Mapped[float] = mapped_column(default=0)
    jogado: Mapped[bool] = mapped_column(default=False)

    genero_id: Mapped[int] = mapped_column(ForeignKey("generos.id"))

    genero: Mapped["Genero"] = relationship(back_populates="jogos")

