class UserView:
    @staticmethod
    def show_register_success():
        print("✔ User Registered Successfully!")

    @staticmethod
    def show_login_success(name):
        print(f"Welcome {name}!")

    @staticmethod
    def show_login_failure():
        print("❌ Incorrect Email or Password")
