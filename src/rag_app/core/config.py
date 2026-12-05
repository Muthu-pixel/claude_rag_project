from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict
from datetime import date

ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=ROOT / ".env", extra="ignore")

    pdf_dir: Path = ROOT / "docs" / "product_pdfs"
    chroma_dir: Path = ROOT / "chroma_db"
    collection_name: str = "product_chunks"
    claude_command: str = "claude"
    db_path: Path = ROOT / "support.db"
    app_today: date | None = None  # set APP_TODAY in .env to test old orders


settings = Settings()