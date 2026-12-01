from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='30 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:26631a8b157d71f2113c0f3a0abb9e513d8897bd'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/jeanmacdu/kraken-bootstrap:26631a8b157d71f2113c0f3a0abb9e513d8897bd',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
