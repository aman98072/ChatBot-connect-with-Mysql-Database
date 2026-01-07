import mysql.connector 
from app.config.config import DB_HOST, DB_NAME, DB_PASSWORD, DB_USER

def dbConn():
    return mysql.connector.connect(
        host = DB_HOST,
        user = DB_USER,
        password = DB_PASSWORD,
        database = DB_NAME,
    )