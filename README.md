Sistema de Ouvidoria (MySQL)

Sobre o Projeto
O Sistema de Ouvidoria é uma aplicação desenvolvida para gerenciar manifestações de usuários, como:
- Reclamações
- Sugestões
- Elogios

Funcionalidades
- Cadastro de manifestações
- Listagem de registros
- Atualização de status
- Exclusão de manifestações
- Integração com MySQL

Tecnologias
- Python
- MySQL
- SQL

Como Executar

1. Clone o repositório:
git clone https://github.com/arthur-moraiss/Sistema-ouvidoria-MQSL.git

2. Acesse a pasta:
cd Sistema-ouvidoria-MQSL

3. Configure o banco de dados:

CREATE DATABASE ouvidoria;

USE ouvidoria;

CREATE TABLE reclamacoes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(30),
    descricao VARCHAR(100),
    status VARCHAR(25),
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

4. Execute:
python main.py

Autores
Juan Carlos Costa de Menezes - 2613080086
Kauã Brandon Pereira Lucena -
Carlos Arthur Morais Santos - 2613080080
Paulo Henrique Santos felipe - 2613080028
