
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

## Architecture Update: Docker Compose Stack

This project now runs using **Docker Compose** with three containerized services:

- **Backend (`FastAPI`)** — REST API powered by Python, `psycopg`, `pandas`, `numpy`, and `uvicorn` (port `8000`)
- **Frontend (`Streamlit`)** — Interactive dashboard with `plotly`, `pandas`, and `numpy` (port `8501`)
- **Database (`PostgreSQL 18`)** — Persistent database with health checks (port `5432`)

QAQCMin is a geochemical software for Mineral Exploration.

#### About

QA/QC is a evaluation process to ensure the confidence in mineral resources analysis.

QAQCMin is a software for control of quality and assurance in geochemical analysis.

The main features of the QAQCMin is the control of: 
* Duplicate 
* Standard 
* Blank Samples

Making plots and report of batch control.

#### Dependencies

* sqlite  
* wxpython
* numpy
* matplotlib

#### Installation 

For windows users: 

Windows installer - [Click here](https://github.com/GuilhermeMene/QAQCMin/releases/download/0.1/QAQCMin.exe)


#### License

QAQCMin is a free software licensed under [MIT License](LICENSE).
