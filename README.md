# Insurance Premium Prediction ML Pipeline

**Live Demo:** [Open the Insurance Premium Predictor](https://insurance-premium-predictor-prashant.onrender.com)

An end-to-end Machine Learning project that predicts an individual's insurance premium category based on demographic, lifestyle, and financial attributes.

The project follows a production-oriented ML architecture with modular pipelines, centralized logging, exception handling, FastAPI backend, Streamlit frontend, Docker support, CI/CD pipeline, and live deployment on Render.

---

## Features

- End-to-End ML Pipeline
- Modular project architecture
- Automated data ingestion
- Data preprocessing and feature engineering
- Model training and serialization
- Prediction pipeline
- FastAPI REST API
- Streamlit Web Application
- Centralized logging
- Custom exception handling
- Docker containerization
- Docker Hub image support
- GitHub Codespaces support
- CI/CD with GitHub Actions
- Live deployment on Render
- Production-ready folder structure

---

## Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python 3.10 |
| Machine Learning | Scikit-Learn |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Backend | FastAPI, Uvicorn |
| Frontend | Streamlit |
| Model Serialization | Pickle |
| Containerization | Docker, Docker Compose |
| Image Registry | Docker Hub |
| Dev Environment | GitHub Codespaces |
| CI/CD | GitHub Actions |
| Deployment | Render |
| Packaging | setuptools |

---

## Live Demo

| Service | URL |
|---------|-----|
| Streamlit Frontend | https://insurance-premium-predictor-prashant.onrender.com |
| FastAPI Health Check | https://insurance-premium-api-prashant.onrender.com/ |
| Swagger API Docs | https://insurance-premium-api-prashant.onrender.com/docs |

> **Note:** Both services use Render's free tier and may sleep when idle. The first request can take 50 seconds or more while a service wakes up.

---

## Project Structure

```
Insurance-Premium-Prediction-ML/
│
├── .streamlit/
│   └── config.toml               # Local Streamlit settings
│
├── .devcontainer/
│   └── devcontainer.json          # GitHub Codespaces configuration
│
├── .github/
│   └── workflows/
│       └── ci_cd.yml              # GitHub Actions CI/CD pipeline
│
├── artifacts/
│   ├── raw.csv
│   ├── train.csv
│   ├── test.csv
│   └── model.pkl
│
├── notebook/
│   ├── insurance.csv
│   └── FE_EDA_and_Model_Training.ipynb
│
├── logs/
│
├── src/
│   ├── components/
│   │   ├── data_ingestion.py
│   │   ├── data_transformation.py
│   │   └── model_trainer.py
│   │
│   ├── pipeline/
│   │   ├── training_pipeline.py
│   │   └── prediction_pipeline.py
│   │
│   ├── logger.py
│   ├── exception.py
│   └── utils.py
│
├── app.py
├── Frontend.py
├── run_local.bat                 # Windows quick start
├── Dockerfile                     # FastAPI backend image
├── Dockerfile.frontend            # Streamlit frontend image
├── docker-compose.yml             # Orchestrates both services
├── render.yaml                    # Render Blueprint for API and frontend
├── requirements.txt
├── setup.py
├── README.md
└── .gitignore
```

---

## Dataset Features

The model is trained using the following input features:

| Feature | Description |
|---------|-------------|
| Age | Age of the individual |
| Height | Height in metres |
| Weight | Weight in kilograms |
| Annual Income | Income in LPA |
| Smoking Status | Whether the individual smokes |
| City | City of residence |
| Occupation | Type of employment |

### Target

Insurance Premium Category (`Low`, `Medium`, `High`)

---

## Render Deployment

The repository's `render.yaml` Blueprint defines separate Docker web services for
the FastAPI API and Streamlit frontend. Both services track the `main` branch.
The Blueprint sets `API_URL` on the frontend to the public HTTPS API address, so
the frontend can reach the API even on Render's free plan.

Pushes to `main` are deployed automatically by Render. Deployment status and logs
are available in the Render dashboard under the `insurance-premium-prediction`
Blueprint.

---

## Option A — Run Locally

### Installation

```bash
git clone https://github.com/prashant311204/Insurance-Premium-Prediction-ML.git
cd Insurance-Premium-Prediction-ML
python -m pip install -r requirements.txt
```

### Train the Model

Place the dataset at `notebook/insurance.csv`, then run:

```bash
python -m src.pipeline.training_pipeline
```

Artifacts generated:

```
artifacts/
├── raw.csv
├── train.csv
├── test.csv
└── model.pkl
```

### Run FastAPI Backend

```bash
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

| | URL |
|--|-----|
| Backend | http://127.0.0.1:8000 |
| Swagger Docs | http://127.0.0.1:8000/docs |

### Run Streamlit Frontend

Open a second terminal:

```bash
python -m streamlit run Frontend.py --server.address 127.0.0.1 --server.port 8501
```

Frontend available at `http://localhost:8501`

### Windows quick start

After installing Python dependencies, double-click `run_local.bat` (or run it
from Command Prompt). It opens the API and frontend in separate terminal
windows. The script uses API port `8001` to avoid common Windows restrictions on
port `8000`; the frontend remains at `http://127.0.0.1:8501`. The project
Streamlit configuration disables usage statistics and headless mode avoids the
first-run email prompt.

```bat
python -m pip install -r requirements.txt
run_local.bat
```

---

## Option B — Run with Docker

### Prerequisites

- Docker installed
- Docker Compose installed

### Steps

**1. Train the model first (only needed once)**

```bash
python -m pip install -r requirements.txt
python -m src.pipeline.training_pipeline
```

**2. Build and start both containers**

```bash
docker compose up --build
```

**3. Access the apps**

| Service | URL |
|---------|-----|
| Streamlit Frontend | http://localhost:8501 |
| FastAPI Backend | http://localhost:8000 |
| Swagger Docs | http://localhost:8000/docs |

**4. Stop the containers**

```bash
docker compose down
```

### Docker Architecture

```
docker-compose
├── backend  (Dockerfile)           → FastAPI on port 8000
└── frontend (Dockerfile.frontend)  → Streamlit on port 8501
```

The frontend container communicates with the backend using the internal Docker network service name `http://backend:8000` — no manual IP configuration needed.

---

## Option C — Run by Pulling Docker Hub Images

The easiest way to run this project — **no code, no Python, no pip needed**. Just Docker.

### Prerequisites

### Steps

**1. Pull both images from Docker Hub**

```bash
docker pull vviiishu/insurance_premium_backend:latest
docker pull vviiishu/insurance_premium_frontend:latest
```

**2. Create a shared network**

```bash
docker network create insurance_network
```

**3. Run the backend container**

```bash
docker run -d \
  --name insurance_backend \
  --network insurance_network \
  -p 8000:8000 \
  vviiishu/insurance_premium_backend:latest
```

**4. Run the frontend container**

```bash
docker run -d \
  --name insurance_frontend \
  --network insurance_network \
  -p 8501:8501 \
  -e API_URL=http://insurance_backend:8000 \
  vviiishu/insurance_premium_frontend:latest
```

**5. Verify both containers are running**

```bash
docker ps
```

**6. Access the apps**

| Service | URL |
|---------|-----|
| Streamlit Frontend | http://localhost:8501 |
| FastAPI Backend | http://localhost:8000 |
| Swagger Docs | http://localhost:8000/docs |

**7. Stop and clean up**

```bash
docker stop insurance_backend insurance_frontend
docker rm insurance_backend insurance_frontend
docker network rm insurance_network
```

---

## Option D — Run on GitHub Codespaces

This repo includes a `.devcontainer/devcontainer.json` configuration that sets up the full environment automatically in GitHub Codespaces with Python 3.10 and Docker pre-installed.

### Steps

**1. Open in Codespaces**

Go to the GitHub repo → click the green **Code** button → **Codespaces** tab → **Create codespace on main**

**2. Wait for setup to complete**

Codespaces will automatically:
- Install Python 3.10
- Install Docker
- Run `python -m pip install -r requirements.txt`

**3. Train the model**

```bash
python -m src.pipeline.training_pipeline
```

**4. Run with Docker Compose**

```bash
docker compose up --build
```

**5. Access the apps**

Go to the **Ports** tab at the bottom of VS Code in the browser:

| Port | Service |
|------|---------|
| 8000 | FastAPI — click globe icon to open Swagger docs |
| 8501 | Streamlit — click globe icon to open the app |

Codespaces provides public HTTPS URLs for each forwarded port automatically.

---

## Prediction Pipeline (without API)

To run predictions directly:

```bash
python -m src.pipeline.prediction_pipeline
```

---

## Workflow

```
Dataset
   │
   ▼
Data Ingestion
   │
   ▼
Train-Test Split
   │
   ▼
Data Transformation
   │
   ▼
Feature Engineering
   │
   ▼
Model Training
   │
   ▼
Model Serialization  →  artifacts/model.pkl
   │
   ▼
Prediction Pipeline
   │
   ├──▶  FastAPI (app.py)
   │         │
   │         ▼
   └──▶  Streamlit (Frontend.py)
              │
              ▼
         Render (Live)
```

---

## API Reference

### POST `/predict`

Predicts the insurance premium category for a given user.

**Request Body**

```json
{
  "age": 30,
  "weight": 65.0,
  "height": 1.70,
  "income_lpa": 10.0,
  "smoker": false,
  "city": "Mumbai",
  "occupation": "private_job"
}
```

**Response**

```json
{
  "predicted_category": "Low"
}
```

**Occupation values:** `retired`, `freelancer`, `student`, `government_job`, `business_owner`, `unemployed`, `private_job`

---

## Future Improvements

- Model Monitoring
- MLflow Integration
- Unit Testing
- Kubernetes Deployment
- Model versioning

---

## Author

**Prashant Kumar Puri**

Data Analyst | Machine Learning | Python | FastAPI | Streamlit | SQL | Power BI
