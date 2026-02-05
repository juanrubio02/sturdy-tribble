from __future__ import annotations
import os

APP_NAME = os.getenv("APP_NAME", "workflow-orchestrator")
ENV = os.getenv("ENV", "dev")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
DB_URL = os.getenv("DB_URL", "sqlite:///./data/data.db")
