# Explainable Academic Productivity Prediction Platform

**End-to-End Multi-Technology DevOps & Reproducible Research Project**

| Field | Details |
| :--- | :--- |
| **Department** | Creative Technologies |
| **Degree Program** | BS Software Engineering |
| **Semester** | VII |
| **Academic Session** | Fall 2026 |
| **Student** | Eshal Fatima Tariq |
| **GitHub Repository** | `DevopsLab_Proj` |

---

## 1. Project Overview

The **Explainable Academic Productivity Prediction Platform** is a research-oriented application designed to analyze student behavioral patterns and predict academic productivity using Machine Learning (ML) and Explainable Artificial Intelligence (XAI).

The research investigates the relationship between digital distraction, social media engagement, study habits, time management, and academic productivity.

The proposed framework combines behavioral feature engineering, Random Forest classification, and explainability techniques such as **SHAP** and **LIME** to generate interpretable predictions.

### Project Objectives
- Analyze the impact of digital behavior on academic productivity.
- Develop behavioral indices from student survey data.
- Apply machine learning for academic productivity prediction.
- Interpret model predictions using SHAP and LIME.
- Integrate research functionality into a full-stack application.
- Maintain reproducible research documentation.
- Apply modern software engineering and DevOps practices.

---

## 2. Research Contribution

### Research Title
**An Explainable Machine Learning Framework for Academic Productivity Prediction Using Digital Distraction and Behavioral Feature Engineering**

### Problem Statement
Excessive social media engagement and digital distractions can influence students' concentration, study routines, and time management.

This research addresses the problem by developing a machine learning framework that analyzes behavioral patterns and provides interpretable academic productivity predictions.

### Baseline Research
Ahmmed et al., *HPrEd: A Tuned Ensemble With Model-Agnostic XAI to Explain Social Media's Association With Academic Productivity*, IEEE Access, 2026.

### Novel Research Contribution
The research introduces five behavioral indices:
- Digital Distraction Index
- Study Focus Score
- Academic Procrastination Index
- Time Management Score
- Digital Dependency Score

These features provide a structured representation of student behavioral patterns.

### Proposed Framework
The proposed framework incorporates:
- Random Forest classification.
- SHAP-based global feature explanations.
- LIME-based local prediction explanations.
- Dataset cleaning and duplicate detection.
- Leakage-aware model evaluation.

---

## 3. Dataset Description

- **Dataset:** Social Media Impact on Students
- **Source:** Mendeley Data

### Dataset Statistics
| Description | Value |
| :--- | :--- |
| Original Records | 1,501 |
| Original Columns | 19 |
| Exact Duplicate Records | 1,130 |
| Corrupted Entries Identified | 6 |
| Unique Records After Cleaning | 371 |

### Data Preprocessing
The preprocessing process includes:
- Dataset inspection and validation.
- Duplicate record identification and removal.
- Handling of corrupted survey responses.
- Categorical response encoding.
- Behavioral feature engineering.
- Correlation-based feature inspection.
- Target leakage prevention.

### Experimental Evaluation
The Random Forest model was evaluated using different data partitioning strategies.

| Evaluation Protocol | Accuracy | Macro-F1 |
| :--- | :--- | :--- |
| Naive Leaky Split | 98.01% | 97.20% |
| Original GroupShuffleSplit | 66.90% | 67.06% |
| Deduplicated GroupShuffleSplit | 62.16% | 55.93% |

The evaluation demonstrates the importance of duplicate removal and appropriate data splitting when measuring model generalization.

---

## 4. Technology Stack

| Component | Technology |
| :--- | :--- |
| Frontend | Next.js |
| Backend | PHP |
| Dependency Management | Composer |
| Research Service | Python / FastAPI |
| Machine Learning | Scikit-learn |
| Prediction Model | Random Forest |
| Explainable AI | SHAP and LIME |
| Database | PostgreSQL |
| Backend Testing | PHPUnit and PHPStan |
| Frontend Validation | ESLint and TypeScript |
| Containerization | Docker |
| Orchestration | Docker Compose |
| CI/CD | GitHub Actions |
| Cloud Infrastructure | AWS EC2 |
| Configuration Management | Ansible |
| Research Publication | Overleaf / LaTeX |

---

## 5. System Architecture

The proposed application follows a multi-service architecture integrating a frontend interface, PHP backend, Python-based research service, and database.

### Architecture Diagram
```text
                     USER
                       |
                       v
              NEXT.JS FRONTEND
                       |
                  REST API
                       |
                       v
                  PHP BACKEND
                  /         \
                 /           \
                v             v
          POSTGRESQL        FASTAPI
           DATABASE        ML SERVICE
                               |
                               v
                        RANDOM FOREST
                               |
                               v
                          SHAP / LIME
                               |
                               v
                       PREDICTION RESULT
                               |
                               v
                          PHP BACKEND
                               |
                               v
                         NEXT.JS UI
```

### Component Responsibilities

#### Frontend – Next.js
- Provides the application interface.
- Collects user input.
- Communicates with the backend REST API.
- Displays prediction results and explanations.

#### Backend – PHP
- Handles application business logic.
- Processes API requests.
- Manages application workflows.
- Coordinates research service communication.
- Handles database operations.

#### Research Service – FastAPI
- Loads the trained machine learning model.
- Receives behavioral input features.
- Generates academic productivity predictions.
- Provides SHAP and LIME explanations.

#### Database – PostgreSQL
- Provides persistent data storage.
- Stores application records and relevant prediction information.

---

## 6. Repository Structure

```text
DevopsLab_Proj/
│
├── backend-php/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── composer.json
│   ├── src/
│   └── tests/
│
├── frontend/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── package.json
│   ├── src/
│   └── tests/
│
├── ml-service/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── model/
│
├── dataset/
│   ├── data.csv
│   ├── data_dictionary.md
│   └── preprocessing/
│
├── ansible/
│   ├── inventory.ini
│   └── install_monitoring.yml
│
├── .github/
│   └── workflows/
│       ├── backend-ci.yml
│       ├── frontend-ci.yml
│       └── integration-e2e.yml
│
├── paper/
│   ├── main.tex
│   ├── references.bib
│   └── Academic_Productivity_Research_Paper.pdf
│
├── compose.yaml
├── .env.example
└── README.md
```

---

## 7. Local Development Environment

### Prerequisites
The development environment uses:
- Git
- PHP
- Composer
- Node.js and npm
- Python
- PostgreSQL
- Docker
- Docker Compose

### Clone Repository
```bash
git clone [https://github.com/EshalFatimaTariq/DevopsLab_Proj.git](https://github.com/EshalFatimaTariq/DevopsLab_Proj.git)
cd DevopsLab_Proj
```

### Backend Dependencies
```bash
cd backend-php
composer install
```

PHP Syntax Validation:
```bash
find . -name "*.php" -exec php -l {} \;
```

PHPUnit Testing:
```bash
./vendor/bin/phpunit
```

PHPStan Analysis:
```bash
./vendor/bin/phpstan analyse
```

### Frontend Dependencies
```bash
cd frontend
npm ci
```

Lint Validation:
```bash
npm run lint
```

Production Build:
```bash
npm run build
```

### Research Service Dependencies
```bash
cd ml-service
python -m venv venv
```

Activate the virtual environment:

- **Windows:**
```bash
venv\Scripts\activate
```

- **Linux/macOS:**
```bash
source venv/bin/activate
```

Install Dependencies:
```bash
pip install -r requirements.txt
```

---

## 8. Docker and Docker Compose

Docker provides containerization for individual application services, while Docker Compose manages their orchestration.

### Environment Configuration
Create the environment file:
```bash
cp .env.example .env
```
Configure the required environment variables according to the application setup.

### Build and Start Application
```bash
docker compose up -d --build
```

### View Running Containers
```bash
docker compose ps
```

### View Application Logs
```bash
docker compose logs -f
```

### Stop Application
```bash
docker compose down
```

### Containerization Features
- Independent service containers.
- Dockerfiles for application components.
- Shared Docker bridge network.
- Environment-based configuration.
- Reproducible application environment.
- Multi-service orchestration.

---

## 9. Continuous Integration and Delivery Architecture

GitHub Actions provides workflow automation for backend validation, frontend validation, and application integration testing.

### Backend CI Pipeline
Workflow: `backend-ci.yml`

The backend validation process covers:
- PHP environment setup.
- Composer dependency installation.
- PHP syntax checking.
- PHPStan static analysis.
- PHPUnit testing.
- Build artifact management.

### Frontend CI Pipeline
Workflow: `frontend-ci.yml`

The frontend validation process covers:
- Node.js environment setup.
- npm dependency installation.
- ESLint validation.
- TypeScript checking.
- Frontend unit testing.
- Production build generation.

### Combined Integration and E2E Pipeline
Workflow: `integration-e2e.yml`

The integration workflow coordinates the application services and validates their communication. It covers:
- Docker Compose service startup.
- Backend API testing.
- Frontend and backend integration.
- Research service communication.
- End-to-end application testing.
- Deployment quality gates.

### CI/CD Workflow Architecture
```text
              GITHUB REPOSITORY
                      |
           +----------+----------+
           |                     |
           v                     v
       BACKEND CI            FRONTEND CI
           |                     |
      PHP VALIDATION        UI VALIDATION
           |                     |
           +----------+----------+
                      |
                      v
              INTEGRATION E2E
                      |
                      v
               DOCKER COMPOSE
                      |
                      v
                 E2E TESTS
                      |
                      v
               QUALITY GATE
```

---

## 10. Cloud Infrastructure – AWS EC2

AWS EC2 provides cloud infrastructure for hosting containerized application services. The deployment architecture uses Docker Engine and Docker Compose to manage the application environment.

### Infrastructure Components
- AWS EC2 virtual machine.
- Ubuntu or Amazon Linux operating system.
- SSH-based server administration.
- Docker Engine.
- Docker Compose.
- AWS Security Groups.
- HTTP and HTTPS application access.

### Security Configuration
| Port | Protocol | Purpose |
| :--- | :--- | :--- |
| 22 | TCP | SSH administration |
| 80 | TCP | HTTP |
| 443 | TCP | HTTPS |

Internal database and research services communicate through the private Docker network.

---

## 11. Ansible Configuration Management

Ansible provides automated configuration management for application containers.

### Inventory
File: `ansible/inventory.ini`

The inventory defines the application containers targeted by configuration management.

### Monitoring Playbook
File: `ansible/install_monitoring.yml`

The playbook manages diagnostic package installation and verification. Its configuration tasks include:
- Identifying target containers.
- Installing monitoring and diagnostic utilities.
- Verifying package availability.
- Maintaining idempotent execution.
- Reporting task results.

### Playbook Execution
```bash
ansible-playbook -i ansible/inventory.ini ansible/install_monitoring.yml
```

---

## 12. Research Manuscript and Publication

The research manuscript is prepared in LaTeX using Overleaf and follows an IEEE journal-style structure.

### Manuscript Contents
- Abstract
- Introduction
- Related Work
- Dataset Description
- Data Preprocessing
- Behavioral Feature Engineering
- Proposed Methodology
- Experimental Results
- Explainable Artificial Intelligence
- System Architecture, DevOps Pipeline and Reproducibility
- Limitations and Future Work
- Conclusion
- References

### Research Files
The `paper/` directory contains:

| File | Description |
| :--- | :--- |
| `main.tex` | LaTeX manuscript source |
| `references.bib` | Bibliographic references |
| `Academic_Productivity_Research_Paper.pdf` | Compiled research manuscript |

**Research Manuscript:** `paper/Academic_Productivity_Research_Paper.pdf`

---

## 13. Testing and Validation Strategy

The project uses multiple testing and validation approaches.

| Testing Level | Tools / Approach |
| :--- | :--- |
| Backend | PHPUnit, PHP syntax validation, PHPStan |
| Frontend | ESLint, TypeScript, unit tests |
| Research Model | Model evaluation and prediction testing |
| API Integration | REST API and HTTP requests |
| Containerization | Docker Compose |
| End-to-End | Playwright or equivalent testing framework |
| Configuration Management | Ansible |

### Application Workflow
1. User accesses the frontend application.
2. User enters behavioral information.
3. Frontend sends a request to the PHP backend.
4. PHP validates and forwards the research request.
5. FastAPI processes the input using the trained model.
6. The model generates a prediction.
7. Explainability functionality provides relevant feature insights.
8. PHP returns the response to the frontend.
9. Frontend displays the research result.

---

## 14. Research Reproducibility

Reproducibility is an important objective of the research and software engineering project. The repository organizes research source code, dataset documentation, preprocessing scripts, model implementation, application configurations, and manuscript files.

The project supports reproducibility through:
- **Version Control:** Git and GitHub maintain source code and project history.
- **Environment Configuration:** `.env.example` documents required environment variables without exposing sensitive credentials.
- **Containerization:** Docker provides isolated application environments.
- **Orchestration:** Docker Compose provides a consistent multi-service execution environment.
- **Automated Validation:** GitHub Actions supports automated software validation.
- **Configuration Management:** Ansible supports repeatable configuration management across application containers.
- **Research Documentation:** Dataset descriptions, preprocessing documentation, and manuscript files maintain research transparency.

These practices contribute to the maintainability, portability, and reproducibility of the research application.

---

## 15. Future Enhancements

Potential improvements include:
- Evaluation using larger and more diverse student datasets.
- Additional machine learning algorithms.
- Improved model calibration and feature selection.
- More comprehensive explainability visualizations.
- Enhanced application monitoring.
- Automated deployment improvements.
- Additional security and performance testing.

---

## 16. Conclusion

The Explainable Academic Productivity Prediction Platform combines machine learning research with modern full-stack software engineering and DevOps practices.

By integrating behavioral feature engineering, Random Forest classification, SHAP, and LIME, the research aims to provide interpretable academic productivity predictions.

The multi-technology architecture brings together Next.js, PHP, FastAPI, and PostgreSQL, supported by containerization, workflow automation, cloud infrastructure, and configuration management.

The project emphasizes:
- Reliable experimental evaluation.
- Explainable machine learning predictions.
- Maintainable software architecture.
- Automated testing and validation.
- Cloud-based deployment infrastructure.
- Reproducible academic research.

---

## 17. Project Links

- **GitHub Repository:** `DevopsLab_Proj`
- **Research Dataset:** Mendeley Data
- **Research Manuscript:** `paper/Academic_Productivity_Research_Paper.pdf`

---

## Academic Information

- **Degree Program:** BS Software Engineering
- **Department:** Creative Technologies
- **Semester:** VII
- **Academic Session:** Fall 2026
- **Student:** Eshal Fatima Tariq
- **Project:** End-to-End Multi-Technology DevOps & Reproducible Research

*Developed as an academic research and software engineering project.*
