# api/erros.py — transforma as recusas das classes em respostas da API

from fastapi import HTTPException


# 403: a pessoa não tem o cargo para fazer isso
def proibido(mensagem="Você não tem permissão para esta operação."):
    return HTTPException(status_code=403, detail=mensagem)


# 404: não achou o que foi pedido
def nao_encontrado(mensagem):
    return HTTPException(status_code=404, detail=mensagem)


# 422: a regra do negócio não deixou (a classe devolveu um motivo)
def recusado(mensagem):
    return HTTPException(status_code=422, detail=mensagem)