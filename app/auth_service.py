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

def fazer_login (email: str, senha_digitada: str) -> bool:
    with engine.connect() as conn:
        resultado = conn.execute(text('''
            SELECT id, nome, senha_hash, ativo
            FROM usuarios
            WHERE email = :email
        '''), {"email": email}).fetchone()

        if not resultado or not resultado.ativo:
            print("Login falhou: E-mail ou senha inválidos.")
            return False

        if verificar_senha(senha_digitada, resultado.senha_hash):
            print(f"Login aprovado! Bem-vindo(a), {resultado.nome}.")
            return True
        else:
            print("Login falhou: E-mail ou senha inválidos.")
            return False
        