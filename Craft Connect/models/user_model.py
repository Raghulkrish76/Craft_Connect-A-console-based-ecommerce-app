from models.db import DB

class UserModel:
    def register(self, name, email, password, role):
        db = DB()
        db.execute(
            "INSERT INTO users (uname,email,passwd,rolee) VALUES (%s,%s,%s,%s)",
            (name, email, password, role)
        )
        db.close()

    def login(self, email, password):
        db = DB()
        db.execute("SELECT * FROM users WHERE email = %s AND passwd = %s", (email, password))
        user = db.fetchone()
        db.close()
        return user
