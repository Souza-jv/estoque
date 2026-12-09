# solicitacoes/servico.py — as regras das solicitações de compra
# As permissões finas (só o supervisor DESTE pedido aprova...) já estão na
# classe SolicitacaoCompra. Aqui a gente busca, chama a classe e responde.

from api.erros import nao_encontrado, proibido, recusado
from produtos import repositorio as repo_produtos
from solicitacoes import repositorio as repo
from solicitacoes.solicitacao import SolicitacaoCompra


def _buscar_ou_404(numero):
    pedido = repo.buscar(numero)
    if pedido is None:
        raise nao_encontrado("Solicitação não encontrada.")
    return pedido


# Se a classe devolveu um motivo, a API responde com ele
def _conferir(erro):
    if erro is not None:
        raise recusado(erro)


def listar(quem):
    lista = []
    for p in repo.listar():
        lista.append(p.para_dicionario())
    return lista


def buscar(numero):
    return _buscar_ou_404(numero).para_dicionario()


# Abre a solicitação com os itens; o supervisor vem do cadastro de quem pede
def criar(quem, itens):
    if not quem.pode("abrir_pedido"):
        raise proibido()
    if quem.supervisor is None:
        raise recusado("Seu cadastro não tem supervisor.")
    if len(itens) == 0:                  # novo: pedido vazio não entra
        raise recusado("Inclua pelo menos um item.")
    pedido = SolicitacaoCompra(repo.proximo_numero(), "Lages", quem.matricula, quem.supervisor)
    for item in itens:
        produto = repo_produtos.buscar(item["codigo"])
        if produto is None:
            raise nao_encontrado("Produto " + item["codigo"] + " não encontrado.")
        _conferir(pedido.adicionar_item(produto.codigo, produto.nome, item["quantidade"]))
    repo.salvar(pedido)
    return pedido.para_dicionario()


def aprovar(quem, numero):
    pedido = _buscar_ou_404(numero)
    _conferir(pedido.aprovar(quem))
    repo.atualizar(pedido)          # novo: grava o status e o histórico no banco
    return pedido.para_dicionario()


def reprovar(quem, numero, motivo):
    pedido = _buscar_ou_404(numero)
    _conferir(pedido.reprovar(quem, motivo))
    repo.atualizar(pedido)          # novo
    return pedido.para_dicionario()


def avancar(quem, numero):
    pedido = _buscar_ou_404(numero)
    _conferir(pedido.avancar(quem))
    repo.atualizar(pedido)          # novo
    return pedido.para_dicionario()


def cancelar(quem, numero, motivo):
    pedido = _buscar_ou_404(numero)
    _conferir(pedido.cancelar(quem, motivo))
    repo.atualizar(pedido)          # novo
    return pedido.para_dicionario()