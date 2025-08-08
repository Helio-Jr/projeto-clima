from sqlalchemy import create_engine, Column, String, Integer, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

# Dados de conexão
usuario = "postgres"
senha = "futurods7"
host = "localhost"
porta = "5432"
banco = "postgres"  # ou o nome do banco que você criou

# String de conexão
DATABASE_URL = f"postgresql://{usuario}:{senha}@{host}:{porta}/{banco}"

# Criando a engine
engine = create_engine(DATABASE_URL)
