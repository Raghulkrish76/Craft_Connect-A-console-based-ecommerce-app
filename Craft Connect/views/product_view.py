class ProductView:
    def show_product_list(self, products):
        for p in products:
            print(f"ID: {p['id']}, Name: {p['pname']}, Category: {p['category']}, Price: {p['price']}, Stock: {p['stock']}")

    def show_message(self, message):
        print(message)
