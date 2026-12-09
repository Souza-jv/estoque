# usuarios/rotas.py — entrar, ver quem sou e sair
# A rota é fina de propósito: recebe, chama o serviço e devolve.

from fastapi import APIRouter
from pydantic import BaseModel

from api.deps import Token, UsuarioAtual
from usuarios import servico

router = APIRouter(prefix="/auth", tags=["Login"])


# O formato do que chega no login (sem um dos campos, o FastAPI recusa com 422)
class LoginEntrada(BaseModel):
    matricula: str
    senha: str


@router.post("/login", summary="Entrar no sistema")
def entrar(dados: LoginEntrada):
    return servico.entrar(dados.matricula, dados.senha)


@router.get("/eu", summary="Quem está logado")
def eu(quem: UsuarioAtual):
    return quem.para_dicionario()


@router.post("/sair", summary="Sair do sistema")
def sair(quem: UsuarioAtual, credencial: Token):
    return servico.sair(credencial.credentials)