"""Run the API: uvicorn main:app --reload"""

from src.composition import build_app

app = build_app()
