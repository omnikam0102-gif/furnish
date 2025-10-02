from django.contrib import admin
from .models import Product, Collection, Order, CartItem, ContactMessage
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
	list_display = ('name', 'price', 'stock', 'featured')
	list_editable = ('stock',)
admin.site.register(Collection)
admin.site.register(Order)
admin.site.register(CartItem)
admin.site.register(ContactMessage)
