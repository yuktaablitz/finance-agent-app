"""Vercel entry point: serves the backend's FastAPI app under /api (the chat UI is index.html at the site root)."""
import os
import sys

from fastapi import FastAPI

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))
from main import app as backend_app  # noqa: E402

app = FastAPI()
app.mount("/api", backend_app)
