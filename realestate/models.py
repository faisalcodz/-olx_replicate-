from django.db import models
from django.contrib.auth.models import User


class RealEstate(models.Model):
    PROPERTY_CHOICES = [
        ('house', 'House'),
        ('apartment', 'Apartment'),
        ('land', 'Land'),
        ('commercial', 'Commercial'),
        ('room', 'Room'),
    ]

    CONDITION_CHOICES = [
        ('new', 'New'),
        ('used', 'Used'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='realestate')
    title = models.CharField(max_length=200)
    description = models.TextField()
    property_type = models.CharField(max_length=20, choices=PROPERTY_CHOICES, default='house')
    condition = models.CharField(max_length=10, choices=CONDITION_CHOICES, default='used')
    price = models.DecimalField(max_digits=14, decimal_places=2)
    area = models.PositiveIntegerField(help_text="Area in sq ft")
    bedrooms = models.PositiveIntegerField(default=1)
    bathrooms = models.PositiveIntegerField(default=1)
    image = models.ImageField(upload_to='realestate_images/', blank=True, null=True)
    location = models.CharField(max_length=200)
    contact_number = models.CharField(max_length=20, default='')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.get_property_type_display()} - {self.title}"

    class Meta:
        ordering = ['-created_at']


class RealEstateImage(models.Model):
    realestate = models.ForeignKey(RealEstate, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='realestate_images/')
    is_primary = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image for {self.realestate.title}"

    class Meta:
        ordering = ['created_at']
