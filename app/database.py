import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

def conectar_postgres():
    usuario = os.getenv("DB_USER")
    senha = os.getenv("DB_PASS")
    host = os.getenv("DB_HOST")
    porta = os.getenv("DB_PORT")
    banco = os.getenv("DB_NAME")

    url = f"postgresql+psycopg://{usuario}:{senha}@{host}:{porta}/{banco}"
    create_engine(url)
    