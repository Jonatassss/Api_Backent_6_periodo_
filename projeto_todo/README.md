# RODAR PROJETO
## Express
Em um terminal, vai até o caminho
```
C:\...\PROJETO_TODO\servico_1_tarefas\servico_1_tarefas-main
```
e digita isso daqui
```
npm run dev
```
## Laravel
Em outro terminal, vai até o caminho
```
C:\...\PROJETO_TODO\servico_2_logs\SoftLog
```
e digita isso daqui
```
php artisan serve
```
## FastAPI
Em outro terminal, vai até o caminho
```
C:\...\PROJETO_TODO\servico_3_analisador
```
e digita isso daqui
```
uvicorn main:app --reload --port 8001
```
# ROTAS

POST /auth/register

{
  "nome": "João",
  "email": "joao@email.com",
  "senha": "123456"
}

POST /auth/login

{
  "email": "joao@email.com",
  "senha": "123456"
}

POST /tarefas
Authorization: Bearer TOKEN

{
  "titulo": "Estudar Node"
}

GET /tarefas
Authorization: Bearer TOKEN

PATCH /tarefas/:id/concluir
Authorization: Bearer TOKEN

GET /analise/resumo
Authorization: Bearer TOKEN