from models.db import DB

class OrderModel:
    def __init__(self):
        self.db = DB()

    def get_orders_by_user(self, user_id):
        query = "SELECT * FROM orders WHERE user_id=%s"
        self.db.execute(query, (user_id,))
        return self.db.fetchall()

    def get_order_items(self, order_id):
        query = "SELECT oi.product_id, p.pname, oi.quantity, oi.price FROM order_items oi JOIN products p ON oi.product_id=p.id WHERE oi.order_id=%s"
        self.db.execute(query, (order_id,))
        return self.db.fetchall()
