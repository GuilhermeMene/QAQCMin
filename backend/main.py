"""
Backend file of QAQCMin - setup of routes and endpoints
"""

import os
import psycopg
from fastapi import FastAPI
from auth import router as auth_router

app = FastAPI(title="QAQCMin API")
app.include_router(auth_router)

DATABASE_URL = os.environ["DATABASE_URL"]

@app.get("/health")
def health():
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT 1")
            row = cursor.fetchone()

    return {"status": "ok", "db": row[0]}
