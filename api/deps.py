# api/deps.py — o que roda ANTES de cada rota
# O FastAPI lê o cabeçalho "Authorization: Bearer <token>" e entrega
# o Usuario logado para a rota. Sem token válido, a rota nem roda.

from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from usuarios import servico as login
from usuarios.usuario import Usuario

_bearer = HTTPBearer()


def usuario_atual(credencial: Annotated[HTTPAuthorizationCredentials, Depends(_bearer)]) -> Usuario:
    return login.quem_esta_logado(credencial.credentials)


# Atalho para usar nas rotas: "quem: UsuarioAtual"
UsuarioAtual = Annotated[Usuario, Depends(usuario_atual)]

# Atalho para a rota de sair, que precisa do próprio token
Token = Annotated[HTTPAuthorizationCredentials, Depends(_bearer)]