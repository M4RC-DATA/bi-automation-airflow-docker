# bi-automation-airflow-docker
"Pipeline de ETL automatizado para ingestão de dados de BI, orquestrado com Apache Airflow, Docker e PostgreSQL.

📋 Sobre o Projeto
O pipeline automatiza o fluxo de dados de vendas, desde a extração de ficheiros brutos (CSV) até à persistência num banco de dados relacional (PostgreSQL). A solução garante que a equipa de Business Intelligence tenha dados atualizados e auditados todas as manhãs, sem necessidade de intervenção manual.

⚙️ Como Utilizar
Pré-requisitos

 instalado no teu computador.

 configurado.

Passo a Passo

Clonar o repositório:

Iniciar a Stack:

Aceder à Interface do Airflow:

URL: http://localhost:8080

Utilizador: airflow | Palavra-passe: airflow

Ativar a DAG:
No painel principal (DAGs), localiza a dag_bi_csv_diario e altera o estado para On.

🕒 Agendamento (Scheduling)
A DAG está configurada com a expressão Cron 0 7 * * *. Isto significa que o pipeline é executado automaticamente todos os dias às 07:00 AM, garantindo que os dados estejam prontos para análise no início do horário comercial.

✍️ Autor
Matheus Augusto R. Cerqueira

RM: 567395

Instituição: FIAP - Data Science (Graduação 2027)
