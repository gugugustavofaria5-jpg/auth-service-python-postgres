from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
from app.database import conectar_postgres
from app.service import gerar_hash_senha, verificar_senha

engine = conectar_postgres()

def registrar_usuario(nome: str, email: str, senha: str):
    senha_criptografada = gerar_hash_senha(senha)

    try:
        with engine.begin() as conn:
            conn.execute(text('''
                INSERT INTO usuarios (nome, email, senha_hash)
                VALUES (:nome, :email, :senha_hash)
            '''), {"nome": nome, "email": email, "senha_hash": senha_criptografada})
        print(f"Usuário {nome} cadastrado com sucesso!")
    except IntegrityError:
        print(f"Erro: O e-mail {email} já está cadastrado.")
        