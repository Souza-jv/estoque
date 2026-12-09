# solicitacoes/rotas.py — solicitações de compra

from fastapi import APIRouter
from pydantic import BaseModel

from api.deps import UsuarioAtual
from solicitacoes import servico

router = APIRouter(prefix="/pedidos", tags=["Solicitações de compra"])


# O formato do que chega: os itens do pedido e o motivo
class ItemEntrada(BaseModel):
    codigo: str
    quantidade: int


class PedidoEntrada(BaseModel):
    itens: list[ItemEntrada]


class MotivoEntrada(BaseModel):
    motivo: str


@router.get("", summary="Listar solicitações")
def listar(quem: UsuarioAtual):
    return servico.listar(quem)


@router.get("/{numero}", summary="Ver uma solicitação")
def buscar(numero: str, quem: UsuarioAtual):
    return servico.buscar(numero)


@router.post("", summary="Abrir solicitação", status_code=201)
def criar(dados: PedidoEntrada, quem: UsuarioAtual):
    itens = [item.model_dump() for item in dados.itens]
    return servico.criar(quem, itens)


@router.patch("/{numero}/aprovar", summary="Aprovar (supervisor)")
def aprovar(numero: str, quem: UsuarioAtual):
    return servico.aprovar(quem, numero)


@router.patch("/{numero}/reprovar", summary="Reprovar com motivo (supervisor)")
def reprovar(numero: str, dados: MotivoEntrada, quem: UsuarioAtual):
    return servico.reprovar(quem, numero, dados.motivo)


@router.patch("/{numero}/avancar", summary="Próxima etapa (almoxarifado)")
def avancar(numero: str, quem: UsuarioAtual):
    return servico.avancar(quem, numero)


@router.patch("/{numero}/cancelar", summary="Cancelar com motivo")
def cancelar(numero: str, dados: MotivoEntrada, quem: UsuarioAtual):
    return servico.cancelar(quem, numero, dados.motivo)