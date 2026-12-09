
# banco/config.py — os dados para o Python entrar no banco da turma
# O banco da avaliação está na nuvem (TiDB Cloud, que funciona como o MySQL).

import certifi

CONFIG = {
    "host": "gateway01.sa-east-1.prod.aws.tidbcloud.com",
    "port": 4000,                      # no TiDB a porta é 4000, não 3306
    "user": "4Uwd7s31frEuxqW.root",   # o prefixo vem antes do ponto
    "password": "UGl7Eu1GcB2VEGvF",     # ← a senha que a professora passa
    "database": "almoxarifado",       # ← o SEU banco (ex.: almox_ana)
    # A nuvem só aceita conexão segura: o certifi entrega o certificado
    "ssl_ca": certifi.where(),
    "ssl_verify_cert": True,
    "ssl_verify_identity": True,
}