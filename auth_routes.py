from fastapi import APIRouter
from models import User, db
from sqlalchemy.orm import sessionmaker

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/") # http://127.0.0.1:8000/auth/
async def index():
    return { "message": "You have accessed the auth routes" }, 200


@auth_router.post("/register")
async def register(name: str, email: str, password: str):
    # Abrir uma nova sessão
    session = sessionmaker()
    Session = Session()

    # Saber se o utilizador já está registado
    user = session.query(User).filter(User.email==email).first()

    if user:
        return { "mensage": "An user with this email alredy exists"}
    else:
        new_user = User(name, email, password)
        session.add(new_user)
        session.commit()
        return { "mensage": "User registered with success"}

# Erros de Segurança no Codigo
# - Paramentro da função ser um user e não "Dados Soltos"
# - Falta o HTTP Code Status´
# - Password não está criptografada
# - Não há fechoda sessão
# - Não há garantia que o commit seja completamente executado


