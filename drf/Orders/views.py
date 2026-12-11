from rest_framework.viewsets import ModelViewSet
from Orders.permissions import IsOwner
from .serializers import OrderSerializer
from .models import Order


# Create your views here.
class OrdersViewSet(ModelViewSet):
    """
    A viewset for viewing and editing user instances.
    """
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsOwner]

    def get_queryset(self):
        return Order.objects.filter(user = self.request.user)

    def perform_create(self, serializer):
        serializer.save(user = self.request.user)
