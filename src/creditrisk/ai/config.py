from pathlib import Path

PROJECT_ROOT = Path(
    __file__
).resolve().parents[3]

MODEL_NAME = "gemma3:4b"

OLLAMA_HOST = "http://localhost:11434"

RAW_DATA_DIR = (
    PROJECT_ROOT
    / "data"
    / "raw_datasets"
)

KNOWLEDGE_BASE_DIR = (
    PROJECT_ROOT
    / "data"
    / "knowledge_base"
)

PARQUET_CACHE_DIR = (
    PROJECT_ROOT
    / "data"
    / "parquet_cache"
)

DUCKDB_PATH = (
    PROJECT_ROOT
    / "data"
    / "cache"
    / "analytics.duckdb"
)

METADATA_DB_PATH = (
    PROJECT_ROOT
    / "data"
    / "knowledge_base"
    / "metadata.duckdb"
)