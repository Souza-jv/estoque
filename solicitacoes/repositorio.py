# solicitacoes/repositorio.py — onde as solicitações de compra ficam guardadas
# Agora no MySQL, em três tabelas: solicitacoes (o pedido), solicitacao_itens
# e solicitacao_historico. As funções têm o mesmo nome de quando era lista.

from datetime import date

from banco.conexao import conectar
from solicitacoes.solicitacao import SolicitacaoCompra

# O começo de todo SELECT da tabela solicitacoes (para não repetir)
_COLUNAS = ("SELECT numero, unidade, solicitante, supervisor, status "
            "FROM solicitacoes")


# Próximo número no formato do sistema: 2026-0001, 2026-0002...
# Olha o maior número do ano que já está no banco e soma 1.
def proximo_numero():
    ano = str(date.today().year)
    with conectar() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute("SELECT MAX(numero) FROM solicitacoes "
                           "WHERE numero LIKE %s", (ano + "-%",))
            ultimo = cursor.fetchone()[0]
    if ultimo is None:                       # nenhum pedido neste ano
        sequencia = 1
    else:                                    # "2026-0002" → 2 → 3
        sequencia = int(ultimo.split("-")[1]) + 1
    return ano + "-" + str(sequencia).zfill(4)


# Busca os itens e o histórico de uma linha e monta o objeto
def _montar(cursor, linha):
    cursor.execute("SELECT codigo, nome, quantidade FROM solicitacao_itens "
                   "WHERE numero = %s ORDER BY ordem", (linha["numero"],))
    itens = cursor.fetchall()
    cursor.execute("SELECT status, quem, nota FROM solicitacao_historico "
                   "WHERE numero = %s ORDER BY ordem", (linha["numero"],))
    historico = cursor.fetchall()
    return SolicitacaoCompra.do_banco(linha, itens, historico)


# Devolve a SolicitacaoCompra com esse número, ou None
def buscar(numero):
    with conectar() as conexao:
        with conexao.cursor(dictionary=True) as cursor:
            # 1) roda o SELECT com o número vindo de fora pelo %s
            cursor.execute(_COLUNAS + " WHERE numero = %s", (numero,))
            # 2) guarda UMA linha
            linha = cursor.fetchone()
            # 3) se não achou, devolve None
            if linha is None:
                return None
            # 4) senão, devolve o objeto montado (ainda dentro do with)
            return _montar(cursor, linha)


# Devolve todas as solicitações, da mais nova para a mais antiga
def listar():
    pedidos = []
    with conectar() as conexao:
        with conexao.cursor(dictionary=True) as cursor:
            # 1) roda o SELECT (sem %s: não tem valor vindo de fora)
            cursor.execute(_COLUNAS + " ORDER BY numero DESC")
            # 2) guarda TODAS as linhas antes de montar os pedidos
            linhas = cursor.fetchall()
            # 3) para cada linha, monta o objeto e põe na lista
            for linha in linhas:
                pedidos.append(_montar(cursor, linha))
    return pedidos


# Grava as linhas do histórico que ainda não estão no banco
def _gravar_historico(cursor, pedido, ja_gravadas):
    for posicao in range(ja_gravadas, len(pedido.historico)):
        h = pedido.historico[posicao]
        cursor.execute("INSERT INTO solicitacao_historico "
                       "(numero, ordem, status, quem, nota) "
                       "VALUES (%s, %s, %s, %s, %s)",
                       (pedido.numero, posicao + 1,
                        h["status"], h["quem"], h["nota"]))


# Guarda uma solicitação nova: o pedido, os itens e o histórico
def salvar(pedido):
    with conectar() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute("INSERT INTO solicitacoes "
                           "(numero, unidade, solicitante, supervisor, status) "
                           "VALUES (%s, %s, %s, %s, %s)",
                           (pedido.numero, pedido.unidade, pedido.solicitante,
                            pedido.supervisor, pedido.status))
            for posicao, item in enumerate(pedido.itens):
                cursor.execute("INSERT INTO solicitacao_itens "
                               "(numero, ordem, codigo, nome, quantidade) "
                               "VALUES (%s, %s, %s, %s, %s)",
                               (pedido.numero, posicao + 1, item["codigo"],
                                item["nome"], item["quantidade"]))
            _gravar_historico(cursor, pedido, 0)
        conexao.commit()          # tudo junto: ou grava o pedido inteiro, ou nada


# Grava o status novo e as linhas novas do histórico
def atualizar(pedido):
    with conectar() as conexao:
        with conexao.cursor() as cursor:
            # 1) troca o status (valores nessa ordem: status, numero)
            cursor.execute("UPDATE solicitacoes SET status = %s "
                           "WHERE numero = %s",
                           (pedido.status, pedido.numero))
            # 2) conta as linhas de histórico que já estão no banco
            cursor.execute("SELECT COUNT(*) FROM solicitacao_historico "
                           "WHERE numero = %s", (pedido.numero,))
            ja_gravadas = cursor.fetchone()[0]
            # 3) grava só as linhas novas
            _gravar_historico(cursor, pedido, ja_gravadas)
        # 4) confirma tudo de uma vez (fora do with do cursor)
        conexao.commit()