import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./data/app.db")
    DEBUG = os.getenv("DEBUG", "False").lower() in ("true", "1", "t")

config = Config()
