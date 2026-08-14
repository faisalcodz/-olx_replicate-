from django.db import models
from django.contrib.auth.models import User


class Car(models.Model):
    CATEGORY_CHOICES = [
        ('sedan', 'Sedan'),
        ('suv', 'SUV'),
        ('hatchback', 'Hatchback'),
        ('truck', 'Truck'),
        ('coupe', 'Coupe'),
        ('van', 'Van'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cars')
    title = models.CharField(max_length=200)
    description = models.TextField()
    make = models.CharField(max_length=100)
    model_name = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='sedan')
    condition = models.CharField(max_length=10, choices=[('new', 'New'), ('used', 'Used')], default='used')
    mileage = models.PositiveIntegerField(help_text="Mileage in km")
    image = models.ImageField(upload_to='car_images/', blank=True, null=True)
    location = models.CharField(max_length=200)
    contact_number = models.CharField(max_length=20, default='')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.year} {self.make} {self.model_name} - {self.title}"

    class Meta:
        ordering = ['-created_at']


class CarImage(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='car_images/')
    is_primary = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image for {self.car.title}"

    class Meta:
        ordering = ['created_at']
