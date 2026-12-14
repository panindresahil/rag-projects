## mysql connection code

import mysql.connector
from mysql.connector import Error
import pandas as pd

CONFIG_DATA = {
    "host": "localhost",
    "user": "root",
    "password": "root",
    "database": "moviesdb",
}


try:
    cnx = mysql.connector.connect(**CONFIG_DATA)

    if cnx.is_connected():
        print("DB Connected Successfully...")
        
        cursor = cnx.cursor()
        query = f"SELECT * FROM movies LIMIT 5"
        cursor.execute(query)
        
        rows = cursor.fetchall()
        for row in rows:
            print(row)

except Error as e:
    print(f"Error Connecting to MySQL: {e}")
    
finally:
    if 'connection' in locals() and cnx.is_connected():
        cursor.close()
        cnx.close()
        print("MySQL connection closed.")