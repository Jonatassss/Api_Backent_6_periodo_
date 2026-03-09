# StudyManager API

API RESTful simples para gerenciamento de usuários, cursos e matrículas, usando **FastAPI** e **SQLAlchemy**.

O projeto foi organizado em camadas para seguir princípios de Arquitetura Limpa: `routes` (controllers/entrada HTTP), `services` (regras de negócio), `repositories` (acesso ao banco via ORM), `entities` (modelos SQLAlchemy) e `core` (configuração e infraestrutura). Dessa forma, cada camada tem uma responsabilidade clara e a lógica de negócio fica isolada dos detalhes de banco e da web.

## Requisitos

- Python 3.11+ instalado

## Instalação

No diretório do projeto:

```bash
pip install -r requirements.txt
```

## Execução

```bash
uvicorn app.main:app --reload
```

A API ficará disponível em `http://localhost:8000`.

Documentação automática do FastAPI:

- Swagger UI: `http://localhost:8000/docs`
- Redoc: `http://localhost:8000/redoc`

## Endpoints principais

- `POST /users` – criar usuário (email único)
- `GET /users` – listar usuários
- `GET /users/{id}` – buscar usuário por id
- `PUT /users/{id}` – atualizar dados do usuário
- `DELETE /users/{id}` – remover usuário

- `POST /courses` – criar curso
- `GET /courses` – listar cursos
- `GET /courses/{id}` – buscar curso por id
- `PUT /courses/{id}` – atualizar curso
- `DELETE /courses/{id}` – remover curso

- `POST /enrollments` – matricular usuário em curso (não permite matrícula duplicada)
- `GET /users/{id}/courses` – retornar dados do usuário e lista de cursos em que ele está matriculado

Todas as respostas seguem o formato:

```json
{
  "success": true,
  "message": "Mensagem opcional",
  "data": {}
}
```

Em caso de erro (ex.: usuário não encontrado, email duplicado, erro de validação), o campo `success` vem como `false`, `message` descreve o problema e `data` é `null` ou contém detalhes da validação.

