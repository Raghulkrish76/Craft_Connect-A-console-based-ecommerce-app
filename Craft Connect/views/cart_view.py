class CartView:
    @staticmethod
    def show_cart(items):
        if not items:
            print("Cart is empty.")
        for item in items:
            print(f"CartID: {item['id']}, Product: {item['pname']}, Quantity: {item['quantity']}, Price: {item['price']}")

    @staticmethod
    def show_message(msg):
        print(msg)

    @staticmethod
    def show_total(total):
        print(f"Total Amount: {total}")
