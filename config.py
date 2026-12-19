import os
from pathlib import Path
from dotenv import load_dotenv
from datetime import timedelta

load_dotenv(Path(__file__).parent / ".env")


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///inventario.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = os.getenv("DEBUG", "True").lower() == "true"
    SESSION_TIMEOUT_MIN = int(os.getenv("SESSION_TIMEOUT_MIN", "15")) #se cierra sesion luego de 15min de inactividad
    PERMANENT_SESSION_LIFETIME = timedelta(minutes=SESSION_TIMEOUT_MIN) #permanecer en la sesion

