from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):

    DATABASE_URL: str
    ADMIN_PASSWORD: str
    ADMIN_EMAIL: str
    ADMIN_PHONE: str
    SECRET_KEY: str
    JWT_ALG: str

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()