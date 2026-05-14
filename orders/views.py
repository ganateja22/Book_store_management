from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Order
from .serializers import OrderSerializer

from users.permissions import IsAdminUserRole


class OrderViewSet(viewsets.ModelViewSet):

    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        user = self.request.user

        if user.role == 'admin':
            return Order.objects.all()

        return Order.objects.filter(user=user)

    def perform_create(self, serializer):

        serializer.save(user=self.request.user)

    def get_permissions(self):

        if self.action in ['update', 'partial_update', 'destroy']:
            return [IsAdminUserRole()]

        return [IsAuthenticated()]