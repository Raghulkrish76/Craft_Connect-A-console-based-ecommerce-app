class OrderView:
    @staticmethod
    def show_orders(orders, order_model):
        if not orders:
            print("No orders found.")
            return
        for order in orders:
            print(f"\nOrder ID: {order['id']}, Total: {order['total_amount']}, Date: {order['order_date']}")
            items = order_model.get_order_items(order['id'])
            for item in items:
                print(f" - Product: {item['pname']}, Quantity: {item['quantity']}, Price: {item['price']}")
