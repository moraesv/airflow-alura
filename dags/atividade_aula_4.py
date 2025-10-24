from airflow.sdk import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import timedelta
import pendulum

with DAG(
  dag_id='atividade_aula_4',
  start_date=pendulum.today('UTC').add(days=-1),
  schedule=timedelta(days=1)
) as dag:
  
  def cumprimentos():
    print("Boas-vindas ao Airflow!")
        
  tarefa = PythonOperator(
    task_id='cumprimentos',
    python_callable=cumprimentos  
  )