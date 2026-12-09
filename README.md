João Vitor Souza de Moraes
Turma de Desenvolvimento de Sistemas - SENAI Otacílio Costa
Período noturno

Este sistema é um almoxarifado comum com todas as principais funções de um controle de estoque.

Pastas:
- api/ - leitura do token e erros da API
- produtos/ - classes, repositório, serviço e rotas do estoque
- usuarios/ - papéis, usuário, controle de acesso (login com token), repositório, serviço e rotas
- solicitacoes/ - a solicitação de compra, com repositório, serviço e rotas
- testes/ - os testes de cada parte do sistema

Como subir a API:

    pip install -r requirements.txt
    uvicorn main:app --reload

Como rodar os testes:

    python -m testes.teste_almoxarifado
    python -m testes.teste_usuario
    python -m testes.teste_controle_acesso
    python -m testes.teste_solicitacao
    python -m testes.teste_api