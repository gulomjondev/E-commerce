from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.exceptions import PermissionDenied
from rest_framework.response import Response

from .models import Order
from .serializers import OrderSerializer

class OrderListCreateView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

class OrderDetailView(generics.RetrieveAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

    def get_obj(self):
        obj = super().get_object()
        if obj.user != self.request.user:
            return PermissionDenied('Product is not yours')
        return obj

class OrderCancelView(generics.RetrieveUpdateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

    def update(self, request, *args, **kwargs):
        order = self.get_object()
        if order.status != Order.status.pending:
            return Response({
                'error': 'Faqat yetkazilayotgan buyurtmani bekor qilish mumkin!'
            }, status=400)
        order.status = 'cancelled'

        order.save()
        return Response({
            'message':'Buyurtma bekor qilindi',
            'data': OrderSerializer(order).data
        })

class AdminOrderListView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAdminUser]

    def get_queryset(self):
        return Order.objects.all().order_by('-created_at')


# Admin — buyurtma statusini o'zgartirish
class AdminOrderUpdateView(generics.UpdateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAdminUser]
    queryset = Order.objects.all()

    def update(self, request, *args, **kwargs):
        order = self.get_object()
        status = request.data.get('status')

        # Status to'g'rimi tekshirish
        valid_statuses = ['being_delivered', 'delivered', 'cancelled']
        if status not in valid_statuses:
            return Response({
                'error': f"Status noto'g'ri! Quyidagilardan birini tanlang: {valid_statuses}"
            }, status=400)

        order.status = status
        order.save()
        return Response({
            'message': 'Status yangilandi!',
            'data': OrderSerializer(order).data
        })

