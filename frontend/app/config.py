"""Frontend configuration."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Frontend server
    FRONTEND_HOST: str = Field(default="0.0.0.0", description="Frontend bind host")
    FRONTEND_PORT: int = Field(default=8080, description="Frontend port")
    STORAGE_SECRET: str = Field(
        default="change-me",
        description="Secret key for NiceGUI user storage encryption",
    )

    # Backend API
    BACKEND_HOST: str = Field(default="localhost", description="Backend host name")
    BACKEND_PORT: int = Field(default=8000, description="Backend port")
    API_BASE_PATH: str = Field(default="/api/v1", description="Base path for backend API")

    @property
    def backend_base_url(self) -> str:
        """Return fully qualified backend API base URL."""
        return f"http://{self.BACKEND_HOST}:{self.BACKEND_PORT}{self.API_BASE_PATH}"


settings = Settings()

