from pydantic_settings import BaseSettings
class Settings(BaseSettings):
    openai_api_key: str
    openai_model: str = "gpt-4o-mini"
    chunk_size: int = 300
    chunk_overlap: int = 50
    top_k: int = 3

    class Config:
        env_file = ".env"

settings = Settings()