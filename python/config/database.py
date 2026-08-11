import os   

from dotenv import load_dotenv
from sqlalchemy import create_engine

# .env laden
load_dotenv()

# Datenbankverbindung aus .env erstellen
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# Connection String für PostgreSQL erstellen
DATABASE_URL = (
    f"postgresql+psycopg://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# SQLAlchemy Engine erstellen
engine = create_engine(DATABASE_URL)

