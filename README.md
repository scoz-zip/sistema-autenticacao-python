SISTEMA DE AUTENTICAÇÃO SEGURO

Projeto desenvolvido em Python com MySQL para demonstrar conceitos de autenticação e segurança.

* FUNCIONALIDADES

- Cadastro de usuários
- Login por e-mail
- Criptografia de senhas com bcrypt
- Validação de e-mails duplicados
- Controle de tentativas de login
- Bloqueio automático após 3 falhas
- Reset de tentativas após login bem-sucedido
- Logs de autenticação
- Auditoria de eventos (SUCESSO, FALHA e BLOQUEADO)

* TECNOLOGIAS UTILIZADAS

- Python
- MySQL
- bcrypt
- mysql-connector-python

* ESTRUTURA DO PROJETO

- main.py → Interface principal do sistema
- usuarios.py → Regras de cadastro e login
- banco.py → Conexão com o banco de dados
- sql/banco.sql → Script de criação do banco

* COMO EXECUTAR

1. Criar o banco de dados utilizando o arquivo sql/banco.sql
2. Instalar as dependências:

pip install -r requirements.txt

3. Executar o sistema:

python main.py

* OBJETIVO

Projeto criado para estudo de autenticação, banco de dados e fundamentos de Cybersecurity.