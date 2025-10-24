from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.python import PythonOperator
from airflow.sdk.execution_time.macros import ds_add
import pendulum
from os.path import join
import pandas as pd
import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables from .env file
env_path = Path(__file__).parents[1] / '.env'
load_dotenv(dotenv_path=env_path)

# Get base path and API key from environment variables, with fallbacks
AIRFLOW_BASE_PATH = os.getenv('AIRFLOW_BASE_PATH')
WEATHER_API_KEY = os.getenv('WEATHER_API_KEY')

with DAG(
    dag_id="dados_climaticos",
    start_date=pendulum.datetime(2022, 8, 22, tz="UTC"),
    schedule='0 0 * * 1', # executar toda segunda feira
) as dag:

    tarefa_1 = BashOperator(
        task_id = 'cria_pasta',
        bash_command = f'mkdir -p "{AIRFLOW_BASE_PATH}/semana={{{{data_interval_end.strftime("%Y-%m-%d")}}}}"'
    )

    def extrai_dados(data_interval_end):
        city = 'Boston'

        URL = join('https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/',
            f'{city}/{data_interval_end}/{ds_add(data_interval_end, 7)}?unitGroup=metric&include=days&key={WEATHER_API_KEY}&contentType=csv')

        dados = pd.read_csv(URL)

        file_path = f'{AIRFLOW_BASE_PATH}/semana={data_interval_end}/'

        dados.to_csv(file_path + 'dados_brutos.csv')
        dados[['datetime','tempmin', 'temp', 'tempmax']].to_csv(file_path + 'temperaturas.csv')
        dados[['datetime', 'description', 'icon']].to_csv(file_path + 'condicoes.csv')

    tarefa_2 = PythonOperator(
        task_id = 'extrai_dados',
        python_callable = extrai_dados,
        op_kwargs = {'data_interval_end': '{{data_interval_end.strftime("%Y-%m-%d")}}'}
    )

    tarefa_1 >> tarefa_2