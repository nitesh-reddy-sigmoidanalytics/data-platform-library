import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        dbname="warehouse",
        user="airflow",
        password="airflow"
    )
