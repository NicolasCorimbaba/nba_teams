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

## Como rodar o projeto

### Pré-requisitos

- Python 3.12.3 (versão utilizada no desenvolvimento)
- Git

### 1. Clonar o repositório

```bash
git clone https://github.com/NicolasCorimbaba/nba_teams.git
cd nba_teams
```

### 2. Criar o ambiente virtual

```bash
python -m venv venv
```

### 3. Ativar o ambiente virtual

Windows (PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

Linux ou macOS:

```bash
source venv/bin/activate
```

### 4. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 5. Executar as migrações

```bash
python manage.py migrate
```

O banco de dados `db.sqlite3` já está incluído no
repositório e contém os registros de teste e o usuário
administrador. Portanto, não é necessário criar um
novo superusuário ou cadastrar os times novamente.

### 6. Iniciar o servidor

```bash
python manage.py runserver
```

### 7. Acessar a aplicação

- Página principal: http://127.0.0.1:8000/
- Painel administrativo: http://127.0.0.1:8000/admin/
- API de times: http://127.0.0.1:8000/api/times/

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

A opção escolhida para a entrega dos registros de teste foi o envio do arquivo `db.sqlite3`.

O banco contém os times cadastrados para teste e o usuário administrador de teste.

## Consumindo a API com Python

O projeto também possui o arquivo `cliente.py`, desenvolvido com a biblioteca Requests.

Com o servidor Django em execução, abra outro terminal, ative o ambiente virtual e execute:

`python cliente.py`

O programa realiza uma requisição GET para listar os times e uma requisição POST para cadastrar um novo time.

A execução repetida desse arquivo pode gerar registros duplicados.