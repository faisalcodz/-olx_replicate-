from django.contrib import admin
from .models import RealEstate, RealEstateImage


class RealEstateImageInline(admin.TabularInline):
    model = RealEstateImage
    extra = 0


class RealEstateAdmin(admin.ModelAdmin):
    inlines = [RealEstateImageInline]


admin.site.register(RealEstate, RealEstateAdmin)
