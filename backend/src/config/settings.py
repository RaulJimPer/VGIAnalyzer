"""Application settings, loaded from environment (``.env``).

No API keys are declared here yet (sources are not approved); this module only
holds non-secret configuration and the database URL. See AGENTS.md.
"""

import os
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv

__all__ = ["Settings", "get_settings"]

_ENV_FILE = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(_ENV_FILE)


def _env_list(name: str) -> list[str]:
    raw = os.getenv(name, "")
    return [item.strip() for item in raw.split(",") if item.strip()]


class Settings:
    """Runtime configuration for the backend."""

    def __init__(self) -> None:
        self.database_url: str = os.getenv(
            "DATABASE_URL", "sqlite+aiosqlite:///./vgianalyzer.db"
        )
        self.sources_enabled: list[str] = _env_list("SOURCES_ENABLED")


@lru_cache
def get_settings() -> Settings:
    return Settings()
