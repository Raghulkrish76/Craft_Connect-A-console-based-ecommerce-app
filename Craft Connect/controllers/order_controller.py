from models.order_model import OrderModel
from views.order_view import OrderView

class OrderController:
    def __init__(self, user_id):
        self.model = OrderModel()
        self.view = OrderView()
        self.user_id = user_id

    def view_orders(self):
        orders = self.model.get_orders_by_user(self.user_id)
        self.view.show_orders(orders, self.model)
