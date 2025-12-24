#    CRAFT CONNECT - CONSOLE BASED INDIAN HANDICRAFT SHOPPING SYSTEM
import mysql.connector
from datetime import datetime

# ------------------- Database Class ---------------
class DB:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "Root@1234",
            database = "craftconnect"
        )
        self.cursor = self.conn.cursor(dictionary=True)
    def execute(self,query,params = None):
        self.cursor.execute(query,params or ())
        if "select" not in query.lower():
            self.conn.commit()
    def fetchall(self):
        return self.cursor.fetchall()
    def fetchone(self):
        return self.cursor.fetchone()
    def close(self):
        self.cursor.close()
        self.conn.close()
