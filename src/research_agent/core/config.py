from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
import os
from dotenv import load_dotenv

is_env = load_dotenv()

if not is_env:
    print("dot env file is not present in root of the porject")
    exit(1)


class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    # LLM Configuration
    llm_provider: str = "google"
    llm_model: str = "gemini-3.5-flash-lite"
    api_key: str = Field(alias="GEMINI_KEY")

    temperature: float = 0.2
    max_output_tokens: int = 4096
    llm_timeout: int = 60

    # Agent Configuration
    max_iterations: int = 10
    max_tool_calls: int = 20
    max_retries: int = 3
    execution_timeout: int = 300

    # Tool Configuration
    enable_tools: bool = True
    tool_timeout: int = 30

    # Memory Configuration
    enable_memory: bool = True
    memory_db_path: str = "data/memory.db"
    memory_retrieval_limit: int = 5

    # Planning Configuration
    enable_planning: bool = True
    max_plan_steps: int = 10
    replan_on_failure: bool = True

    # Evaluation Configuration
    enable_evaluation: bool = True
    require_citations: bool = True

    # Logging Configuration
    log_level: str = "INFO"


GEMINI_KEY: str = os.getenv("GEMINI_API") or ""
settings = Settings(GEMINI_KEY=GEMINI_KEY)
