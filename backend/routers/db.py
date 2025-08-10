from fastapi import Depends
import mysql.connector

def get_db_conntion():
    connection=mysql.connector.connect(
        host='localhost',
        port=3306,
        user="root",
        password="root",
        database="onlinediary"
    )
    return connection

def get_db():
    connection=get_db_conntion()
    db=connection.cursor()

    try:
        yield db
    finally:
        db.close()
        connection.close()