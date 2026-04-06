from sqlalchemy import Column, Integer, String, Boolean
from database import Base


class Tarefa(Base):
    __tablename__ = "tarefas"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(100))
    concluida = Column(Boolean, default=False)
    usuario_id = Column(Integer)  # O "dono" da tarefa