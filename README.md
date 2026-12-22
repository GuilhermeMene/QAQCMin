
<p align="center">
  <a href="#">
    <img src="https://github.com/GuilhermeMene/QAQCMin/blob/main/frontend/assets/qaqcmin_icon.png" style="max-width:100%;" alt="Icon">
</a>

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.40+-FF4B4B?logo=streamlit&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18-4169E1?logo=postgresql&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Docker%20Compose-Enabled-2496ED?logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green.svg)

_____________

**QAQCMin** is a quality assurance and quality control (QA/QC) software designed for geochemical analysis in mineral exploration and resource estimation.

In mineral resource evaluation, QA/QC ensures the accuracy, precision, and reliability of laboratory assay data. QAQCMin streamlines this process by automating batch control checks, visualizations, and reporting.

### Key Features

- **Duplicate Analysis** — Evaluate precision and sample preparation repeatability.
- **Standard (CRM) Control** — Monitor analytical accuracy against certified reference materials.
- **Blank Sample Monitoring** — Detect potential contamination during sample preparation and assaying.
- **Interactive Plots & Batch Reports** — Generate visual control charts and summary reports for batch approval.

### Architecture Update: Docker Compose Stack

This project now runs using **Docker Compose** with three containerized services:

- **Backend (`FastAPI`):** REST API powered by Python, `psycopg`, `pandas`, `numpy`, `pydantic`, `pwdlib`, `pyjwt` and `uvicorn` (port `8000`)
- **Frontend (`Streamlit`):** Interactive dashboard with `plotly`, `pandas`, `streamlit`, `requests` and `numpy` (port `8501`)
- **Database (`PostgreSQL 18`):** Persistent database with health checks (port `5432`)
- **Infrastructure:** Docker Compose

### License

QAQCMin is a free software licensed under [MIT License](LICENSE).
