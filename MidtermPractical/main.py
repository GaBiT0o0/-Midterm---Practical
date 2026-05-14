from fastapi import FastAPI, HTTPException
from sqlmodel import Session, select
from database import engine, create_db
from models import User
from security import hash_password, verify_password

app = FastAPI()

@app.get("/")
def root():
    return {"message": "API funcionando correctamente"}
@app.on_event("startup")
def on_startup():
    create_db()
@app.post("/register")
def register(username: str, password: str):

    with Session(engine) as session:

        existing_user = session.exec(
            select(User).where(User.username == username)
        ).first()

        if existing_user:
            raise HTTPException(
                status_code=400,
                detail="El usuario ya existe"
            )

        hashed = hash_password(password)

        user = User(
            username=username,
            hashed_password=hashed
        )

        session.add(user)
        session.commit()

        return {"message": "Usuario registrado"}

@app.post("/login")
def login(username: str, password: str):

    with Session(engine) as session:

        user = session.exec(
            select(User).where(User.username == username)
        ).first()

        if not user:
            raise HTTPException(
                status_code=401,
                detail="Credenciales incorrectas"
            )

        if not verify_password(
            password,
            user.hashed_password
        ):
            raise HTTPException(
                status_code=401,
                detail="Credenciales incorrectas"
            )

        return {"message": "Login exitoso"}