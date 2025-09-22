from django.db import models

class TiffinItem(models.Model):
    CATEGORY_CHOICES = [
        ('Thali', 'Thali'),
        ('Main', 'Main Dish'),
        ('Rice/Roti', 'Rice & Roti'),
        ('Snack', 'Snack'),
        ('Beverage', 'Beverage'),
        ('Dessert', 'Dessert')
    ]
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, default="Maharashtrian")
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    available = models.BooleanField(default=True)
    image = models.ImageField(upload_to='tiffins/', null=True, blank=True)

    def __str__(self):
        return self.name
