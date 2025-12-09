import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="db",          # nome do serviço no docker-compose
        user="root",
        password="root",
        database="crud_carros"
    )