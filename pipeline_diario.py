from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import pandas as pd
from sqlalchemy import create_engine
import os

# 1. Configurações base
default_args = {
    'owner': 'seu_nome',
    'start_date': datetime(2026, 2, 18),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# 2. A Lógica do ETL com CSV
def extrair_e_carregar_csv():
    # Caminho dentro do container (mapeado via volume no docker-compose)
    caminho_csv = '/opt/airflow/dags/vendas_diarias.csv' 
    
    if not os.path.exists(caminho_csv):
        raise FileNotFoundError(f"O arquivo {caminho_csv} não foi encontrado!")

    # EXTRAÇÃO: Lendo o CSV
    df = pd.read_csv(caminho_csv)
    
    # TRANSFORMAÇÃO: Adicionando data de processamento para o BI
    df['data_processamento'] = datetime.now()
    
    # CARGA: Conectando no Postgres (serviço 'postgres' do teu docker-compose)
    engine = create_engine('postgresql://airflow:airflow@postgres:5432/airflow')
    
    # Persistindo no banco
    df.to_sql('tabela_vendas_bi', engine, if_exists='append', index=False)
    print(f"Sucesso! {len(df)} linhas inseridas no banco.")

# 3. Definição da DAG (O que faltava para aparecer na interface)
with DAG(
    'dag_pipeline_diario',
    default_args=default_args,
    description='Pipeline de CSV para o BI',
    schedule='0 7 * * *', # Agendado para as 07:00 todos os dias
    catchup=False
) as dag:

    tarefa_etl = PythonOperator(
        task_id='processar_csv_vendas',
        python_callable=extrair_e_carregar_csv
    )