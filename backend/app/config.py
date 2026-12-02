import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass(frozen=True)
class Settings:
    llm_provider: str
    llm_base_url: str
    llm_model: str
    llm_api_key: str
    llm_timeout_seconds: float
    llm_mock_fallback: bool


def get_settings() -> Settings:
    load_env_file()

    return Settings(
        llm_provider=os.getenv("LLM_PROVIDER", "mock").strip().lower(),
        llm_base_url=os.getenv("LLM_BASE_URL", "http://127.0.0.1:1234/v1").rstrip("/"),
        llm_model=os.getenv("LLM_MODEL", "qwen3-8b-instruct").strip(),
        llm_api_key=os.getenv("LLM_API_KEY", "lm-studio").strip(),
        llm_timeout_seconds=float(os.getenv("LLM_TIMEOUT_SECONDS", "60")),
        llm_mock_fallback=_env_bool("LLM_MOCK_FALLBACK", default=True),
    )


def _env_bool(name: str, default: bool) -> bool:
    value = os.getenv(name)

    if value is None:
        return default

    return value.strip().lower() in {"1", "true", "yes", "on"}


def load_env_file() -> None:
    env_path = find_env_file()

    if env_path is None:
        return

    for line in env_path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()

        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue

        key, value = stripped.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def find_env_file() -> Optional[Path]:
    candidates = [
        Path.cwd() / ".env",
        Path.cwd() / "backend" / ".env",
        Path(__file__).resolve().parents[1] / ".env",
        Path(__file__).resolve().parents[2] / ".env",
    ]

    for candidate in candidates:
        if candidate.exists():
            return candidate

    return None
