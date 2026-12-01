# NBA Teams - API de Times da NBA

## Sobre o projeto

Projeto desenvolvido para a disciplina de Programação para Internet da Universidade Estadual do Norte do Paraná (UENP).

O projeto consiste em uma API desenvolvida com Django para o gerenciamento de times da NBA, permitindo listar, buscar, cadastrar, alterar e excluir registros.

A aplicação também possui uma página web que consome a API utilizando JavaScript e fetch, permitindo realizar operações sem recarregar a página.

## Tecnologias utilizadas

- Python 3.12.3
- Django 6.1.3
- SQLite
- HTML
- CSS
- JavaScript
- Requests

## Como rodar

Com o repositório clonado, abra o terminal na pasta do projeto e execute:

1. `python -m venv venv`
2. `venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. `python manage.py migrate`
5. `python manage.py runserver`

## Endereços

- Página principal: http://127.0.0.1:8000/
- Painel administrativo: http://127.0.0.1:8000/admin/
- API: http://127.0.0.1:8000/api/times/

## Admin

- Usuário: admin
- Senha: senhaadmin123

## Rotas da API

| Método | URL | Descrição | Respostas |
|---|---|---|---|
| GET | `/api/times/` | Lista todos os times | 200 |
| POST | `/api/times/` | Cadastra um time | 201, 400 |
| GET | `/api/times/<id>/` | Busca um time pelo ID | 200, 404 |
| PUT | `/api/times/<id>/` | Altera um time | 200, 400, 404 |
| DELETE | `/api/times/<id>/` | Exclui um time | 204, 404 |

## Banco de dados

O projeto utiliza o banco de dados SQLite.

A opção escolhida para a entrega dos registros de teste foi o envio do arquivo `db.sqlite3`, incluído neste repositório.

O banco contém os times cadastrados para teste e o usuário administrador de teste. Portanto, não é necessário cadastrar os times novamente ou criar um novo superusuário.

## Consumindo a API com Python

O projeto também possui o arquivo `cliente.py`, desenvolvido com a biblioteca Requests.

Com o servidor Django em execução, abra outro terminal, ative o ambiente virtual e execute:

`python cliente.py`

O programa realiza uma requisição GET para listar os times e uma requisição POST para cadastrar um novo time.

A execução repetida desse arquivo pode gerar registros duplicados.