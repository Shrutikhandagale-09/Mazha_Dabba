from django.db import models
from users.models import User
from menu.models import TiffinItem

PAYMENT_CHOICES = (
    ('cod', 'Cash on Delivery'),
    ('upi', 'UPI'),
    ('netbanking', 'Net Banking'),
)

class Order(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    item = models.ForeignKey(TiffinItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES)
    delivery_boy = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='deliveries')
    status = models.CharField(max_length=20, default='Pending')
    otp = models.CharField(max_length=6, blank=True, null=True)
    feedback = models.TextField(blank=True, null=True)
    rating = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    paid = models.BooleanField(default=False)

    def __str__(self):
        return f"Order #{self.id} - {self.customer.username}"
