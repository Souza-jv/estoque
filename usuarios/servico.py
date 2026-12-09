# usuarios/servico.py — as regras de quem entra no sistema

from fastapi import HTTPException

from usuarios import repositorio as repo
from usuarios.controle_acesso import CREDENCIAL_INVALIDA


# Confere matrícula e senha; devolve o token e os dados de quem entrou
def entrar(matricula, senha):
    token = repo.controle().entrar(matricula, senha)
    if token is None:
        raise HTTPException(status_code=401, detail=CREDENCIAL_INVALIDA)
    usuario = repo.buscar(matricula)
    return {"token": token, "usuario": usuario.para_dicionario()}


# Descobre quem é o dono do token (ou barra com 401)
def quem_esta_logado(token):
    usuario = repo.controle().usuario_logado(token)
    if usuario is None:
        raise HTTPException(status_code=401, detail="Entre no sistema primeiro.")
    return usuario


# Sai do sistema
def sair(token):
    repo.controle().sair(token)
    return {"mensagem": "Até logo!"}