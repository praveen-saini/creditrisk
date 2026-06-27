from ollama import Client

from .config import (
    OLLAMA_HOST
)

client = Client(
    host=OLLAMA_HOST
)