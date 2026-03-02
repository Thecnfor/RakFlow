from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    MONGO_URI: str
    MYSQL_URI: str
    REDIS_URL: str
    SECRET_KEY: str
    
    # Vector DB Path (Local)
    VECTOR_DB_PATH: str = "./chroma_db"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
