import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

# .env laden
load_dotenv()

# Datenbankverbindung aus .env laden
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# Sichere PostgreSQL Connection URL erstellen
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=int(DB_PORT),
    database=DB_NAME,
)

# SQLAlchemy Engine mit SSL für Neon erstellen
engine = create_engine(
    DATABASE_URL,
    connect_args={"sslmode": "require"}
)