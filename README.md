
<p align="center">
  <a href="#">
    <img src="https://github.com/GuilhermeMene/QAQCMin/blob/main/assets/qaqcmin_icon.png" style="max-width:100%;" alt="Icon">
</a>
<p align="center">
  <a href="#">
    <img src="https://img.shields.io/github/license/GuilhermeMene/QAQCMin?style=for-the-badge" style="max-width:100%;" alt="License">
  </a>
  <a href="#">
    <img src="https://img.shields.io/github/repo-size/GuilhermeMene/QAQCMin?style=for-the-badge" style="max-width:100%;" alt="Repo Size">
  </a>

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

- **Backend (`FastAPI`)** — REST API powered by Python, `psycopg`, `pandas`, `numpy`, and `uvicorn` (port `8000`)
- **Frontend (`Streamlit`)** — Interactive dashboard with `plotly`, `pandas`, and `numpy` (port `8501`)
- **Database (`PostgreSQL 18`)** — Persistent database with health checks (port `5432`)

### License

QAQCMin is a free software licensed under [MIT License](LICENSE).
