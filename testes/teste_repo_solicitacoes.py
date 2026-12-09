# testes/teste_repo_solicitacoes.py — o repositório lê as solicitações do banco?
# Só LÊ o banco (não grava nada). Rode:   python -m testes.teste_repo_solicitacoes
from solicitacoes import repositorio as repo

print("Próximo número:", repo.proximo_numero())

pedido = repo.buscar("2026-0001")
print("Achou:", pedido.numero, "|", pedido.status)
print("Itens:")
for item in pedido.itens:
    print("  ", item["codigo"], item["nome"], item["quantidade"])
print("Histórico:", len(pedido.historico), "linha(s)")

print("Não existe:", repo.buscar("2026-9999"))

lista = repo.listar()
print("Total de solicitações:", len(lista))
for p in lista:
    print("  ", p.numero, p.status)