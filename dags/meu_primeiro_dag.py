from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.empty import EmptyOperator
from datetime import timedelta
import pendulum
import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables from .env file
env_path = Path(__file__).parents[1] / '.env'
load_dotenv(dotenv_path=env_path)

# Get base path from environment variable, with fallback
AIRFLOW_BASE_PATH = os.getenv('AIRFLOW_BASE_PATH')

with DAG(
  dag_id='meu_primeiro_dag',
  start_date=pendulum.today('UTC').add(days=-2),
  schedule=timedelta(days=1)
) as dag:
  
  tarefa_1 = EmptyOperator(task_id='tarefa_1')
  
  tarefa_2 = EmptyOperator(task_id='tarefa_2')
  
  tarefa_3 = EmptyOperator(task_id='tarefa_3')
  
  tarefa_4 = BashOperator(
    task_id='cria_pasta',
    bash_command=f'mkdir -p "{AIRFLOW_BASE_PATH}/pasta{{{{data_interval_end}}}}"'
  )
  
  tarefa_1 >> [tarefa_2, tarefa_3]
  tarefa_3 >> tarefa_4