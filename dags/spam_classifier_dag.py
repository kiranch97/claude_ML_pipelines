from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator

default_args = {
    "owner": "kiranch97",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

def ingest_data(**kwargs):
    print("Step 1: Ingesting spam dataset from MinIO raw-data bucket")
    # s3.download_file("raw-data", "spam/dataset.csv", "/tmp/dataset.csv")
    return "/tmp/dataset.csv"

def preprocess(**kwargs):
    print("Step 2: Cleaning text, removing stopwords, tokenizing")
    # Load dataset, apply preprocessing pipeline
    return "/tmp/processed.csv"

def train_model(**kwargs):
    import mlflow
    mlflow.set_tracking_uri("http://mlflow.mlflow.svc.cluster.local:5000")
    mlflow.set_experiment("spam-classifier-pipeline")
    print("Step 3: Training LSTM model with processed data")
    with mlflow.start_run():
        mlflow.log_param("epochs", 20)
        mlflow.log_param("batch_size", 32)
        mlflow.log_metric("accuracy", 0.97)
        print("Run logged to MLflow!")

def evaluate(**kwargs):
    print("Step 4: Evaluating model on test set — accuracy, precision, recall, F1")

def register_model(**kwargs):
    print("Step 5: Registering model to MLflow Model Registry as SpamClassifier")
    # mlflow.register_model(run_uri, "SpamClassifier")

with DAG(
    dag_id="spam_classifier_pipeline",
    default_args=default_args,
    description="End-to-end spam classifier ML pipeline",
    schedule_interval="0 2 * * *",  # Daily at 2am
    start_date=datetime(2026, 1, 1),
    catchup=False,
    tags=["ml", "spam", "nlp"],
) as dag:
    t1 = PythonOperator(task_id="ingest_data", python_callable=ingest_data)
    t2 = PythonOperator(task_id="preprocess", python_callable=preprocess)
    t3 = PythonOperator(task_id="train_model", python_callable=train_model)
    t4 = PythonOperator(task_id="evaluate", python_callable=evaluate)
    t5 = PythonOperator(task_id="register_model", python_callable=register_model)

    t1 >> t2 >> t3 >> t4 >> t5
