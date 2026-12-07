from django.apps import AppConfig


class OrdersConfig(AppConfig):
    name = 'Orders'

    def ready(self):
        import Orders.signals
