from models.user_model import UserModel
from views.user_view import UserView
from controllers.product_controller import ProductController
from controllers.cart_controller import CartController
from controllers.order_controller import OrderController

class UserController:
    def __init__(self):
        self.model = UserModel()

    def register(self):
        name = input("Enter Name: ")
        email = input("Enter Email: ")
        password = input("Enter Password: ")
        role = input("Enter Role (buyer/seller): ")
        self.model.register(name, email, password, role)
        UserView.show_register_success()

    def login(self):
        email = input("Enter Email: ")
        password = input("Enter Password: ")
        user = self.model.login(email, password)
        if user:
            UserView.show_login_success(user['uname'])
            role = user['rolee']
            user_id = user['id']

            if role == "buyer":
                cart_controller = CartController(user_id)
                order_controller = OrderController(user_id)
                while True:
                    print("\n--- Buyer Menu ---")
                    print("1. Browse Products")
                    print("2. Cart Menu")
                    print("3. View Orders")
                    print("4. Logout")
                    choice = input("Enter choice: ")
                    if choice == "1":
                        ProductController(0).browse_products()
                    elif choice == "2":
                        cart_controller.buyer_menu()
                    elif choice == "3":
                        order_controller.view_orders()
                    elif choice == "4":
                        break
            else:  # seller
                ProductController(user_id).seller_menu()

        else:
            UserView.show_login_failure()
