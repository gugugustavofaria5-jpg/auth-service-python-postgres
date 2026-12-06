import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Carrega os dados do arquivo .env
load_dotenv()

def conectar_postgres():
    usuario = os.getenv("DB_USER")
    senha = os.getenv("DB_PASS")
    host = os.getenv("DB_HOST")
    porta = os.getenv("DB_PORT")
    banco = os.getenv("DB_NAME")

    url = f"postgresql+psycopg://{usuario}:{senha}@{host}:{porta}/{banco}"
    return create_engine(url)

# Teste rápido de conexão
if __name__ == "__main__":
    engine = conectar_postgres()
    with engine.connect() as conn:
        resultado = conn.execute(text("SELECT version();")).fetchone()
        print("Conecte com sucesso! Versão do PostgreSQL:")
        print(resultado[0])
