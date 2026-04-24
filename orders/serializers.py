from rest_framework import serializers
from .models import Order, OrderItem
# from product.models import Product


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.SerializerMethodField()
    total = serializers.SerializerMethodField()

    class Meta:
        model = OrderItem
        fields = [
            'id',
            'product',
            'product_name',
            'quantity',
            'price',
            'total'
        ]
        read_only_fields = ['price']


    def get_product_name(self, obj):
        return obj.product.name

    def get_total(self, obj):
        return obj.price * obj.quantity


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    status_display = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = [
            'id',
            'status',
            'status_display',
            'address',
            'items',
            'total_price',
            'created_at'
        ]
        read_only_fields = ['total_price', 'status']

    def get_status_display(self, obj):
        return obj.get_status_display()

    def create(self, validated_data):
        # 1. items ni ajratib olamiz
        items_data = validated_data.pop('items')

        # 2. Login qilgan userni olamiz
        user = self.context['request'].user

        # 3. Order yaratamiz
        order = Order.objects.create(user=user, **validated_data)

        # 4. Har bir item uchun
        total = 0
        for item_data in items_data:
            product = item_data['product']
            quantity = item_data['quantity']
            price = product.price  # mahsulot narxini olamiz

            # 5. OrderItem yaratamiz
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=price
            )

            # 6. Jami narxni hisoblaymiz
            total += price * quantity

        # 7. Umumiy narxni saqlaymiz
        order.total_price = total
        order.save()

        return order