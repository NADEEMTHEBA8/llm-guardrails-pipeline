from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "LLMGuardrailsPipeline"
    target_p99_latency_ms: float = 15.0
    blocking_rate_target: float = 1.0 # 100% blocking rate against jailbreaks

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()
