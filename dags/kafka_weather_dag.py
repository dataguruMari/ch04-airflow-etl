from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from scripts.kafka_consumer import consume_weather_kafka
from scripts.transform import transform_weather_data
from scripts.load import load_weather_data

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2025, 1, 1),
    'email_on_failure': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    dag_id='kafka_weather_etl',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False,
    description='Consume Kafka weather stream and load to PostgreSQL',
) as dag:

    consume_task = PythonOperator(
        task_id='consume_kafka',
        python_callable=consume_weather_kafka
    )

    transform_task = PythonOperator(
        task_id='transform_data',
        python_callable=transform_weather_data
    )

    load_task = PythonOperator(
        task_id='load_data',
        python_callable=load_weather_data
    )

    consume_task >> transform_task >> load_task
