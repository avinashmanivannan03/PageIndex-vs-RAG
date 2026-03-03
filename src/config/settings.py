from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    groq_api_key: str = Field(..., env="GROQ_API_KEY")
    pageindex_api_key: str = Field(..., env="PAGEINDEX_API_KEY")

    llm_model: str = Field("llama-3.3-70b-versatile", env="LLM_MODEL")
    embedding_model: str = Field("text-embedding-3-small", env="EMBEDDING_MODEL")

    data_dir: Path = Field(default=Path("./data"), env="DATA_DIR")
    storage_dir: Path = Field(default=Path("./.storage"), env="STORAGE_DIR")

    pageindex_base_url: str = Field("https://api.pageindex.ai", env="PAGEINDEX_BASE_URL")

    app_name: str = "PageIndex vs Traditional RAG Service"
    environment: str = Field("local", env="ENVIRONMENT")

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False)


settings = Settings()

# Ensure directories exist at import time
settings.data_dir.mkdir(parents=True, exist_ok=True)
(settings.data_dir / "raw").mkdir(parents=True, exist_ok=True)
(settings.data_dir / "processed").mkdir(parents=True, exist_ok=True)
settings.storage_dir.mkdir(parents=True, exist_ok=True)
# Application settings
