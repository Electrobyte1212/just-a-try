from django.contrib import admin
from .models import record,reservation,Product,cart_items
# Register your models here.
admin.site.register(record)
admin.site.register(reservation)
admin.site.register(Product)
admin.site.register(cart_items)