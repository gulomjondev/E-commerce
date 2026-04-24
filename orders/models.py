from django.db import models

from product.models import Product
from users.models import Address, User


class Order(models.Model):

    STATUS_CHOICES = (
    ('pending', 'Yetkazilmoqda'),
    ('delivered', 'Yetkazildi'),
    ('cancelled', 'Bekor qilindi'),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='orders',
    )
    address = models.ForeignKey(
        Address,
        on_delete=models.SET_NULL,
        null=True,
    )
    status = models.CharField(choices=STATUS_CHOICES, default='being delivered',max_length=50)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s order {self.status}"


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items',
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
    )
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.product.name} {self.quantity} {self.price}"

    @property
    def total(self):
        return self.quantity * self.price
