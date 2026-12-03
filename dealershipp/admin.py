from django.contrib import admin
from .models import Car, Inquiry


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('year', 'make', 'model', 'price', 'mileage', 'seller', 'is_sold', 'created_at')
    list_filter = ('make', 'fuel_type', 'transmission', 'is_sold')
    search_fields = ('make', 'model', 'description')


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ('car', 'buyer_name', 'buyer_email', 'buyer_phone', 'created_at')