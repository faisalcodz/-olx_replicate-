from django.db import models
from django.contrib.auth.models import User


class Phone(models.Model):
    CONDITION_CHOICES = [
        ('new', 'New'),
        ('used', 'Used'),
    ]

    STORAGE_CHOICES = [
        ('16', '16 GB'),
        ('32', '32 GB'),
        ('64', '64 GB'),
        ('128', '128 GB'),
        ('256', '256 GB'),
        ('512', '512 GB'),
        ('1024', '1 TB'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='phones')
    title = models.CharField(max_length=200)
    description = models.TextField()
    brand = models.CharField(max_length=100)
    model_name = models.CharField(max_length=100)
    storage = models.CharField(max_length=10, choices=STORAGE_CHOICES, default='128')
    condition = models.CharField(max_length=10, choices=CONDITION_CHOICES, default='used')
    price = models.DecimalField(max_digits=12, decimal_places=2)
    image = models.ImageField(upload_to='phone_images/', blank=True, null=True)
    location = models.CharField(max_length=200)
    contact_number = models.CharField(max_length=20, default='')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.brand} {self.model_name} - {self.title}"

    class Meta:
        ordering = ['-created_at']


class PhoneImage(models.Model):
    phone = models.ForeignKey(Phone, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='phone_images/')
    is_primary = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image for {self.phone.title}"

    class Meta:
        ordering = ['created_at']
