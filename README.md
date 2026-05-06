<div align="center">
  <img src="https://images.unsplash.com/photo-1499346030926-9a72daac6c63?auto=format&fit=crop&w=800&q=80" alt="Aqua-Auditor Hero" width="800" style="border-radius: 12px;"/>
  <h1>💧 Aqua-Auditor</h1>
  <p><strong>Enterprise-Grade Cooling Water Footprint Measurement for AI Inference</strong></p>

  [![Build Status](https://img.shields.io/badge/build-passing-brightgreen)](#)
  [![License](https://img.shields.io/badge/license-MIT-blue.svg)](#)
  [![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](#)
  [![Docker](https://img.shields.io/badge/docker-ready-blue)](#)
</div>

---

## 📌 Overview
Aqua-Auditor is a modern telemetry dashboard designed to measure the estimated **cooling water footprint** for large-scale AI inference workloads. The estimates are dynamically adjusted based on **regional Water Usage Effectiveness (WUE)** to provide highly accurate geographic metrics.

## 🏗 Architecture
The application is built on a scalable, decoupled architecture:
* **Frontend:** Streamlit running a highly customized, glassmorphic UI.
* **Backend:** FastAPI offering high-performance, async calculation endpoints.
* **Infrastructure:** Fully containerized using Docker Compose.

```mermaid
graph LR
    A[User / Browser] -->|HTTP 8501| B(Streamlit Frontend)
    B -->|REST API| C(FastAPI Backend)
    C -->|Calculation| D[(Regional WUE Data)]
```

## 🚀 Quick Start (Docker)

The fastest way to spin up the infrastructure is via Docker Compose.

```bash
# Clone the repository and navigate to the directory
cd aqua-auditor

# Build and start the containers in detached mode
docker compose up --build -d
```

- **Frontend UI:** `http://localhost:8501`
- **Backend API:** `http://localhost:8000`
  - Health check: `/healthz`
  - Swagger Docs: `/docs`

## 💻 Local Development

To run the application locally without Docker, ensure you have Python 3.11+ installed.

### 1. Setup Virtual Environment
```bash
python -m venv .venv
# On Windows
.venv\Scripts\Activate.ps1
# On macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Run Backend
```bash
cd aqua-auditor-backend
uvicorn main:app --reload --port 8000
```

### 3. Run Frontend
In a new terminal window (with the venv activated):
```bash
cd aqua-auditor-frontend
streamlit run app.py
```

---

## ✉️ Contact & Support

**Maintained By:** Aqua Infrastructure Team  
**Issue Tracker:** [GitHub Issues](#)  
**Lead Maintainer:** Manisha ([LinkedIn](#) | [GitHub](#))  

*(Note: For enterprise support and SLA inquiries, please contact your account manager.)*
