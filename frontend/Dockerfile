FROM python:3.12-slim

WORKDIR /app

COPY frontend/requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

COPY frontend/ /app/

#For now the Dockerfile from backend and frontend are the same
