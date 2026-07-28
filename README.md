# 🔐 Sistema de Login API

API REST desenvolvida em Python utilizando Flask, MySQL, JWT e Bcrypt para autenticação segura de usuários.

## 🚀 Tecnologias

* Python
* Flask
* MySQL
* JWT
* Bcrypt
* python-dotenv

## 📋 Funcionalidades

* Cadastro de usuários
* Login com JWT
* Rotas protegidas
* Alteração de senha com Bcrypt
* Controle de tentativas de login
* Bloqueio após múltiplas falhas
* Logs de autenticação

## 📁 Estrutura

```text
Sistema_Login/
├── app.py
├── auth.py
├── usuarios.py
├── database.py
├── .env
└── requirements.txt
```

## 🔒 Segurança

* Senhas armazenadas com hash Bcrypt
* Tokens JWT com expiração
* Variáveis sensíveis em `.env`
* Decorator para proteção de rotas

## ▶️ Executando o projeto

```bash
pip install -r requirements.txt
python app.py
```

## 📌 Principais Endpoints

| Método | Endpoint       | Descrição          |
| ------ | -------------- | ------------------ |
| POST   | /login         | Autenticação       |
| GET    | /usuarios      | Lista usuários     |
| GET    | /usuario/<id>  | Busca usuário      |
| PUT    | /usuario/<id>  | Atualiza usuário   |
| DELETE | /usuario/<id>  | Remove usuário     |
| GET    | /me            | Perfil autenticado |
| PUT    | /alterar_senha | Altera senha       |

## 👨‍💻 Autor

Lucas Scoz Santos

GitHub: https://github.com/scoz-zip
