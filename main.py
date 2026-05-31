from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional  # ← IMPORTANTE: Importar Optional para campo opcional
from database import SessionLocal, Cliente, get_db

app = FastAPI(title="API de Clientes")

# Modelo de dados para CRIAR um cliente (entrada)
class ClienteCreate(BaseModel):
    nome: str
    email: str
    telefone: Optional[str] = None  # ← campo opcional
    cidade: Optional[str] = None    # ← campo opcional

# Modelo de dados para RESPONDER com um cliente (saída)
class ClienteResponse(BaseModel):
    id: int
    nome: str
    email: str
    telefone: Optional[str] = None  # ← campo opcional
    cidade: Optional[str] = None    # ← campo opcional

# Rota inicial
@app.get("/")
def root():
    return {"mensagem": "API de Clientes funcionando!"}

# Rota: Listar todos os clientes
@app.get("/clientes", response_model=List[ClienteResponse])
def listar_clientes(db: Session = Depends(get_db)):
    return db.query(Cliente).all()

# Rota: Buscar um cliente por ID
@app.get("/clientes/{cliente_id}", response_model=ClienteResponse)
def buscar_cliente(cliente_id: int, db: Session = Depends(get_db)):
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return cliente

# Rota: Criar um novo cliente
@app.post("/clientes", response_model=ClienteResponse)
def criar_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    # Verificar se email já existe
    existe = db.query(Cliente).filter(Cliente.email == cliente.email).first()
    if existe:
        raise HTTPException(status_code=400, detail="Email já cadastrado")
    
    # Criar novo cliente
    novo_cliente = Cliente(
        nome=cliente.nome,
        email=cliente.email,
        telefone=cliente.telefone,
        cidade=cliente.cidade
    )
    db.add(novo_cliente)
    db.commit()
    db.refresh(novo_cliente)
    return novo_cliente

# Rota: Atualizar um cliente
@app.put("/clientes/{cliente_id}", response_model=ClienteResponse)
def atualizar_cliente(cliente_id: int, cliente_data: ClienteCreate, db: Session = Depends(get_db)):
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    
    cliente.nome = cliente_data.nome
    cliente.email = cliente_data.email
    cliente.telefone = cliente_data.telefone
    cliente.cidade = cliente_data.cidade
    
    db.commit()
    db.refresh(cliente)
    return cliente

# Rota: Deletar um cliente
@app.delete("/clientes/{cliente_id}")
def deletar_cliente(cliente_id: int, db: Session = Depends(get_db)):
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    
    db.delete(cliente)
    db.commit()
    return {"mensagem": "Cliente deletado com sucesso"}