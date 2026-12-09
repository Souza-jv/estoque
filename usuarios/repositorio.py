# usuarios/repositorio.py — onde os usuários ficam guardados
# Por enquanto, em listas na memória, dentro de um ControleAcesso.
# Quando entrar o MySQL, só este arquivo muda: as funções continuam
# com o mesmo nome e devolvem as mesmas coisas.

from usuarios.controle_acesso import ControleAcesso
from usuarios.usuario import Usuario

_acesso = ControleAcesso()
_acesso.cadastrar(Usuario("1001", "Ana Souza", "senai123", ["solicitante"], supervisor="1002"))
_acesso.cadastrar(Usuario("1002", "Bruno Lima", "senai123", ["supervisor", "solicitante"]))
_acesso.cadastrar(Usuario("1003", "Carla Mendes", "senai123", ["almoxarifado"]))
_acesso.cadastrar(Usuario("1004", "Diego Rocha", "senai123", ["admin"]))


# Devolve o objeto ControleAcesso (usuários + sessões)
def controle():
    return _acesso


# Devolve o Usuario com essa matrícula, ou None
def buscar(matricula):
    return _acesso.buscar(matricula)


# Devolve a lista de usuários
def listar():
    return _acesso.usuarios