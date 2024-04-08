from django.apps import apps
from django.contrib import admin

from .models import *

# Register your models here.
admin.site.site_header = "CED ONLINE STORE"
admin.site.site_title = "CED Shopping"


class ProductAdmin(admin.ModelAdmin):
    list_display = ('title','price','category','description')
    search_fields = ('title','category')
    list_editable = ('price','category',)


admin.site.register(Products,ProductAdmin)
admin.site.register(Order)
admin.site.register(Customer)
admin.site.register(OrderItem)
admin.site.register(Slides)
admin.site.register(Blog)
admin.site.register(About)

