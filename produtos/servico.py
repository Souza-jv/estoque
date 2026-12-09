# produtos/servico.py — as regras de produtos e estoque

from api.erros import nao_encontrado, proibido, recusado
from produtos import repositorio as repo


# Qualquer pessoa logada vê o estoque
def listar(quem):
    if not quem.pode("ver_produtos"):
        raise proibido()
    return repo.almoxarifado().listar()


# Dá entrada no estoque: só o almoxarifado, quantidade positiva e produto que existe
def entrada(quem, codigo, qtd):
    # 1. quem está pedindo pode movimentar o estoque?
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")
    # 2. a quantidade precisa ser maior que zero
    if qtd <= 0:
        raise recusado("A quantidade precisa ser maior que zero.")
    # 3. o Almoxarifado devolve False se o produto não existe
    if repo.almoxarifado().entrada(codigo, qtd) is False:
        raise nao_encontrado("Produto não encontrado.")
    return repo.buscar(codigo).listar_produtos()


# Tira do estoque: mesma permissão, produto que existe e saldo suficiente
def saida(quem, codigo, qtd):
    # 1. mesma permissão da entrada
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")
    # 2. o produto precisa existir
    produto = repo.buscar(codigo)
    if produto is None:
        raise nao_encontrado("Produto não encontrado.")
    # 3. o produto devolve False se não tem saldo
    if produto.saida(qtd) is False:
        raise recusado("Saldo insuficiente: há " + str(produto.quantidade) + " em estoque.")
    return produto.listar_produtos()