# 232033_DEVOPS — Explainable Academic Productivity Prediction Platform

> **An Explainable Machine Learning Framework for Academic Productivity Prediction Using Digital Distraction and Behavioral Feature Engineering**

- **Student Roll Number:** `232033`
- **Program:** BS Software Engineering (Semester VII)
- **Dataset:** [Mendeley Data `zv45t3hx2r/1`](https://data.mendeley.com/datasets/zv45t3hx2r/1)
- **Reference Paper:** [HPred — Tuned Ensemble with Model-Agnostic XAI](https://elmi.hbku.edu.qa/en/publications/hpred-a-tuned-ensemble-with-model-agnostic-xai-to-explain-social-/)

## System Architecture

```mermaid
flowchart LR
    U[Student Browser] --> FE[Next.js 15 Frontend :3000]
    FE --> BE[PHP 8.3 REST API :8080]
    BE --> DB[(PostgreSQL 16 :5432)]
    BE --> ML[FastAPI ML + XAI Service :8000]
    ML --> RF[Random Forest + SHAP/LIME]
```

## Actual Evaluation Metrics (Recomputed from `train.py`)

| Protocol | Accuracy | Macro-F1 |
|---|---|---|
| Naive Leaky Split | `0.9801` | `0.9720` |
| Original GroupShuffleSplit | `0.6690` | `0.6706` |
| **Deduplicated GroupShuffleSplit (Production)** | **`0.6216`** | **`0.5593`** |

## Quick Start (Docker Compose)

```bash
cp .env.example .env
docker compose up -d --build
```

- **Frontend:** http://localhost:3000
- **PHP Backend API:** http://localhost:8080/api/health
- **FastAPI ML Service:** http://localhost:8000/health

## CI/CD Workflows
1. `.github/workflows/backend-ci.yml` — PHP 8.3 syntax lint, PHPStan, PHPUnit
2. `.github/workflows/frontend-ci.yml` — Node 22, TypeScript check, ESLint, Next.js build
3. `.github/workflows/integration-e2e.yml` — Docker Compose build, API health checks, pytest, Playwright E2E

## Ansible Monitoring
```bash
ansible-playbook -i ansible/inventory.ini ansible/install_monitoring.yml
```

## Journal Paper
IEEE LaTeX source is located in `paper/main.tex` and `paper/references.bib`.
*(Note: PDF compilation requires a local TeX Live / Overleaf environment.)*
