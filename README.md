# 📇 Godoy Contatos

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flet](https://img.shields.io/badge/Flet-02569B?style=for-the-badge&logo=flutter&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)

## 1. Sobre o Projeto

Este projeto foi desenvolvido como parte da minha jornada prática de aprendizado em desenvolvimento de software e construção de interfaces. O **Godoy Contatos** nasceu com o objetivo de consolidar meus conhecimentos na criação de telas interativas, fluxo de navegação entre rotas, validação de formulários e integração completa com banco de dados relacional para gerenciamento de usuários e agendas pessoais.

---

## 2. O que o Projeto Faz

A aplicação oferece uma experiência completa de gerenciamento de contatos vinculada a cada usuário autenticado:

* **Autenticação e Cadastro de Usuários:** Telas dedicadas para criação de conta e login com validação de campos vazios e feedback visual via notificações (`SnackBar`).
* **Tela Inicial (Boas-vindas):** Apresentação institucional da plataforma com navegação intuitiva através de barra inferior (`NavigationBar`).
* **Gestão de Contatos:** Tela dividida em dois painéis — um formulário para cadastro de novos contatos (nome, telefone, e-mail e endereço) e uma lista dinâmica que permite **favoritar** ou **excluir** registros em tempo real.
* **Listagem Geral:** Visualização completa e organizada de todos os contatos cadastrados pelo usuário logado.

---

## 3. Tecnologias e Tomada de Decisão

* **Python & Flet:** Construção da interface gráfica reativa e gerenciamento de rotas diretamente em Python, permitindo foco total na lógica da aplicação.
* **SQL (Banco de Dados Relacional):** Persistência estruturada de usuários (`tb_usuarios`) e contatos (`tb_contatos`) com relacionamento por chave estrangeira.


---

## 4. Estrutura dos Arquivos

git clone https://github.com/rodrigogfilho-cloud/Projeto-Gestor-De-Contatos.git

---

## 5. Estrutura dos Arquivos

```text
├── _docs/
│   ├── DER-gestor_de_contatos.png
│   └── ER Diagram0.asta
├── migrate/
│   └── script_bd.sql
├── src/
│   ├── database/
│   │   ├── __pycache__/
│   │   └── conexao.py
│   ├── img/
│   │   ├── img-tela-de-cadastro.png
│   │   ├── img-todos-contatos.png
│   │   ├── logo-godoy-contatos.png
│   │   ├── personagem-godoy-contatos.png
│   │   └── personagens-trocando-contato.png
│   ├── models/
│   │   ├── __pycache__/
│   │   ├── tb_contatos_model.py
│   │   └── tb_usuario_model.py
│   └── views/
│       ├── __pycache__/
│       ├── cadastro_contato.py
│       ├── cadastro_usuario_view.py
│       ├── login_usuario_view.py
│       ├── tela_inicial.py
│       └── todos_contatos_view.py
├── main.py
├── README.md
├── requirements.txt
├── teste_cadastro_contatp.py
└── teste_cadastro.py
