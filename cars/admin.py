from django.contrib import admin
from .models import Car, CarImage


class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 0


class CarAdmin(admin.ModelAdmin):
    inlines = [CarImageInline]


admin.site.register(Car, CarAdmin)
