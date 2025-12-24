from models.cart_model import CartModel
from views.cart_view import CartView
from controllers.product_controller import ProductController

class CartController:
    def __init__(self, user_id):
        self.model = CartModel()
        self.view = CartView()
        self.user_id = user_id

    def buyer_menu(self):
        while True:
            print("\n--- Buyer Menu ---")
            print("1. Browse Products")
            print("2. Add to Cart")
            print("3. View Cart")
            print("4. Remove from Cart")
            print("5. Checkout")
            print("6. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                ProductController(0).browse_products()  # 0 because buyer doesn't need seller_id

            elif choice == "2":
                product_id = int(input("Product ID: "))
                quantity = int(input("Quantity: "))
                self.model.add_to_cart(self.user_id, product_id, quantity)
                self.view.show_message("Item added to cart!")

            elif choice == "3":
                items = self.model.view_cart(self.user_id)
                self.view.show_cart(items)

            elif choice == "4":
                cart_id = int(input("Cart ID to remove: "))
                self.model.remove_from_cart(self.user_id, cart_id)
                self.view.show_message("Item removed from cart!")

            elif choice == "5":
                total, msg = self.model.checkout(self.user_id)
                self.view.show_message(msg)
                if total:
                    self.view.show_total(total)

            elif choice == "6":
                break
