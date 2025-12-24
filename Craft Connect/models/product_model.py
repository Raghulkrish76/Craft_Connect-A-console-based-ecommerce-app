from models.db import DB

class ProductModel:
    def __init__(self):
        self.db = DB()

    def add_product(self, pname, category, origin, price, stock, seller_id):
        query = "INSERT INTO products (pname, category, origin, price, stock, seller_id) VALUES (%s,%s,%s,%s,%s,%s)"
        self.db.execute(query, (pname, category, origin, price, stock, seller_id))

    def update_product(self, product_id, price, stock, seller_id):
        query = "UPDATE products SET price=%s, stock=%s WHERE id=%s AND seller_id=%s"
        self.db.execute(query, (price, stock, product_id, seller_id))

    def delete_product(self, product_id, seller_id):
        query = "DELETE FROM products WHERE id=%s AND seller_id=%s"
        self.db.execute(query, (product_id, seller_id))

    def get_all_products(self):
        self.db.execute("SELECT * FROM products WHERE stock>0")
        return self.db.fetchall()
