# banco/conexao.py — abre a conexão com o MySQL
# Todo repositório chama conectar() quando precisa falar com o banco.

import mysql.connector

from banco.config import CONFIG


# Abre uma conexão nova e devolve. Quem chama fecha (com o with).
def conectar():
    return mysql.connector.connect(**CONFIG)