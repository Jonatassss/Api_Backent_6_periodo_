from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:@localhost/tarefas"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Aqui criamos a fábrica de sessões
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Aqui criamos a Base que você tentou usar na classe Tarefa
Base = declarative_base()