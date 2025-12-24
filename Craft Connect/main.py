from controllers.user_controller import UserController

def main():
    controller = UserController()

    while True:
        print("\n--- Craft Connect: User Menu ---")
        print("1. Register User")
        print("2. Login User")
        print("3. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            uname = input("Enter username: ")
            email = input("Enter email: ")
            passwd = input("Enter password: ")
            rolee = input("Enter role (buyer/seller): ")
            controller.register_user(uname, email, passwd, rolee)

        elif choice == "2":
            email = input("Enter email: ")
            passwd = input("Enter password: ")
            controller.login_user(email, passwd)

        elif choice == "3":
            print("Exiting...")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
