from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = 'sqlite:///tasks.db'

    secret_key: str = '1234'
    algorithm: str = 'HS256'
    access_token_expire_minutes: int = 30

    cors_origins: list = ['*']

    rate_limit: str = '100/minute'

    class Config:
        env_file = '.env'

settings = Settings()