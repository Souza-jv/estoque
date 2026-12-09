# produtos/repositorio.py — onde os produtos ficam guardados
# Reaproveita a classe Almoxarifado da entrega: ela já é uma lista de produtos.

from produtos.almoxarifado import Almoxarifado
from produtos.produto import Produto

_almox = Almoxarifado("Lages")
_almox.adicionar(Produto("P001", "Luva de vaqueta", 12, 18.50))
_almox.adicionar(Produto("P002", "Óculos de proteção", 3, 12.25))
_almox.adicionar(Produto("P003", "Broca 8 mm", 0, 9.75))
_almox.adicionar(Produto("P004", "Paquímetro 150 mm", 8, 85.00))


# Devolve o objeto Almoxarifado com todos os produtos
def almoxarifado():
    return _almox


# Devolve o Produto com esse código, ou None
def buscar(codigo):
    return _almox.buscar(codigo)