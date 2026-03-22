# claude_ML_pipelines: Apache Airflow on Kubernetes

> P5 MLOps — Automated ML Pipelines with Apache Airflow  
> Part of the kiranch97 Solutions Architecture

---

## Overview

Deploys **Apache Airflow** on Kubernetes for automating ML workflows:

- **Scheduler** — triggers DAG runs on schedule or manually
- **Webserver** — UI to monitor/trigger pipelines, NodePort 30095
- **Worker** — executes pipeline tasks (KubernetesExecutor)
- **PostgreSQL** — Airflow metadata database
- **Redis** — Celery broker (optional)

---

## Architecture

```
  Data Scientist triggers DAG
              |
  +----------v----------+
  | Airflow Webserver   |  NodePort: 30095
  | UI + REST API       |  Ingress: airflow.local
  +----------+----------+
             |
  +----------v----------+
  | Airflow Scheduler   |  Reads DAGs from PVC
  | (cron-based)        |  Triggers runs
  +----------+----------+
             |
  +----------v----------+
  | KubernetesExecutor  |  Spawns K8s pods per task
  | (task pods)         |
  +---------------------+
```

---

## Sample ML DAG (spam_classifier_pipeline)

```
  ingest_data -> preprocess -> train_model -> evaluate -> register_to_mlflow
```

---

## Directory Structure

```
claude_ML_pipelines/
├── README.md
├── dags/
│   └── spam_classifier_dag.py   # Sample ML pipeline DAG
└── k8s/
    ├── manifests.yaml            # All K8s resources
    └── airflow-config.yaml      # Airflow ConfigMap
```

---

## Deploy

```bash
git clone https://github.com/kiranch97/claude_ML_pipelines.git
cd claude_ML_pipelines
kubectl apply -f k8s/
```

Add to /etc/hosts: `127.0.0.1  airflow.local`

---

## Access

| Service | URL | Credentials |
|---------|-----|-------------|
| Airflow UI | http://localhost:30095 | admin / admin |
| Airflow Ingress | http://airflow.local:30080 | admin / admin |

---

## Cleanup

```bash
kubectl delete namespace airflow
```

## Author
**kiranch97** — Built collaboratively with Claude AI | March 2026
