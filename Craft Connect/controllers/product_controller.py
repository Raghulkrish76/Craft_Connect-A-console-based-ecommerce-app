from models.product_model import ProductModel
from views.product_view import ProductView

class ProductController:
    def __init__(self, seller_id=None):
        self.model = ProductModel()
        self.view = ProductView()
        self.seller_id = seller_id

    def seller_menu(self):
        while True:
            print("\n--- Seller Menu ---")
            print("1. Add Product")
            print("2. Update Product")
            print("3. Delete Product")
            print("4. Exit")
            choice = input("Choose: ")

            if choice == "1":
                pname = input("Product Name: ")
                category = input("Category: ")
                origin = input("Origin: ")
                price = float(input("Price: "))
                stock = int(input("Stock: "))
                self.model.add_product(pname, category, origin, price, stock, self.seller_id)
                self.view.show_message("Product added successfully!")

            elif choice == "2":
                product_id = int(input("Product ID to update: "))
                price = float(input("New Price: "))
                stock = int(input("New Stock: "))
                self.model.update_product(product_id, price, stock, self.seller_id)
                self.view.show_message("Product updated successfully!")

            elif choice == "3":
                product_id = int(input("Product ID to delete: "))
                self.model.delete_product(product_id, self.seller_id)
                self.view.show_message("Product deleted successfully!")

            elif choice == "4":
                break

    def browse_products(self):
        products = self.model.get_all_products()
        self.view.show_product_list(products)
