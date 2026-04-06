from pydantic import BaseModel

class ResumoTarefas(BaseModel):
    usuarioId: int
    total: int
    concluidas: int
    pendentes: int

    class Config:
        from_attributes = True