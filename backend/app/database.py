import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Carga las variables del archivo .env ubicado en la raíz del proyecto
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "../../.env"))

# Lee cada variable desde el entorno (no las escribe fijas en el código)
POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
POSTGRES_DB = os.getenv("POSTGRES_DB")
POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")

# Arma la URL de conexión que entiende SQLAlchemy + psycopg2
DATABASE_URL = (
    f"postgresql+psycopg2://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
    f"@localhost:{POSTGRES_PORT}/{POSTGRES_DB}"
)

# Crea el "motor" de conexión a la base de datos
engine = create_engine(DATABASE_URL)

# Crea una fábrica de sesiones (cada petición a la API abrirá y cerrará una)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Clase base de la que van a heredar nuestros modelos (tablas) en SQLAlchemy
Base = declarative_base()