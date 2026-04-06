from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models, schemas, database

app = FastAPI()


# Função para obter uma sessão do banco e fechar depois do uso
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/analisador/{usuario_id}", response_model=schemas.ResumoTarefas)
def ler_resumo(usuario_id: int, db: Session = Depends(get_db)):
    # 1. Contagem Total
    total = db.query(models.Tarefa).filter(models.Tarefa.usuario_id == usuario_id).count()

    # 2. Contagem de Concluídas
    concluidas = db.query(models.Tarefa).filter(
        models.Tarefa.usuario_id == usuario_id,
        models.Tarefa.concluida == True
    ).count()

    # 3. Cálculo de Pendentes
    pendentes = total - concluidas

    return {
        "usuarioId": usuario_id,
        "total": total,
        "concluidas": concluidas,
        "pendentes": pendentes
    }