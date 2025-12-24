from models.db import DB
from datetime import datetime

class CartModel:
    def __init__(self):
        self.db = DB()

    def add_to_cart(self, user_id, product_id, quantity):
        query = "INSERT INTO cart (user_id, product_id, quantity) VALUES (%s, %s, %s)"
        self.db.execute(query, (user_id, product_id, quantity))

    def remove_from_cart(self, user_id, cart_id):
        query = "DELETE FROM cart WHERE id=%s AND user_id=%s"
        self.db.execute(query, (cart_id, user_id))

    def view_cart(self, user_id):
        query = "SELECT c.id, p.pname, c.quantity, p.price FROM cart c JOIN products p ON c.product_id=p.id WHERE c.user_id=%s"
        self.db.execute(query, (user_id,))
        return self.db.fetchall()

    def checkout(self, user_id):
        # Fetch items
        query = "SELECT c.product_id, c.quantity, p.price, p.stock FROM cart c JOIN products p ON c.product_id=p.id WHERE c.user_id=%s"
        self.db.execute(query, (user_id,))
        items = self.db.fetchall()

        if not items:
            return None, "Cart is empty."

        # Calculate total
        total = sum(item['quantity']*item['price'] for item in items)

        # Create order
        self.db.execute("INSERT INTO orders (user_id, total_amount, order_date) VALUES (%s, %s, %s)",
                        (user_id, total, datetime.now()))
        order_id = self.db.cursor.lastrowid

        # Insert order_items & update stock
        for item in items:
            self.db.execute("INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (%s, %s, %s, %s)",
                            (order_id, item['product_id'], item['quantity'], item['price']))
            self.db.execute("UPDATE products SET stock = stock - %s WHERE id = %s",
                            (item['quantity'], item['product_id']))

        # Clear cart
        self.db.execute("DELETE FROM cart WHERE user_id=%s", (user_id,))

        return total, "Order placed successfully!"
