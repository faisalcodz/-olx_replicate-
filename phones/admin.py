from django.contrib import admin
from .models import Phone, PhoneImage


class PhoneImageInline(admin.TabularInline):
    model = PhoneImage
    extra = 0


class PhoneAdmin(admin.ModelAdmin):
    inlines = [PhoneImageInline]


admin.site.register(Phone, PhoneAdmin)
