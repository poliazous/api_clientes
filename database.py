from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from typing import Optional  # ← IMPORTANTE: Importar Optional

# CONEXÃO COM O BANCO DE DADOS
DATABASE_URL = "postgresql://postgres:xxx@localhost:5432/clientes_db"

# Criar o motor de conexão
engine = create_engine(DATABASE_URL)

# Criar sessões
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Classe base para os modelos
Base = declarative_base()

# Definir o modelo Cliente
class Cliente(Base):
    __tablename__ = "clientes"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    telefone = Column(String, nullable=True)   # Optional no banco
    cidade = Column(String, nullable=True)     # Optional no banco

# Criar as tabelas no banco de dados
Base.metadata.create_all(bind=engine)

# Função para obter a sessão do banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()