# testes/teste_tabelas.py — o banco da avaliação está pronto?
# Só LÊ o banco (não apaga nada). Rode:   python -m testes.teste_tabelas
from banco.conexao import conectar

TABELAS = ["produtos", "usuarios", "usuario_papeis",
           "solicitacoes", "solicitacao_itens", "solicitacao_historico"]

with conectar() as conexao:
    with conexao.cursor() as cursor:
        cursor.execute("SELECT DATABASE()")
        print("Conectado ao banco:", cursor.fetchone()[0])
        for tabela in TABELAS:
            cursor.execute("SELECT COUNT(*) FROM " + tabela)
            print(tabela.ljust(22), cursor.fetchone()[0], "linha(s)")