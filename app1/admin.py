from django.contrib import admin
from .models import CustomUser,Restaurants,Menu,Booking

# Register your models here.

admin.site.register(CustomUser)
admin.site.register(Restaurants)
admin.site.register(Menu)
admin.site.register(Booking)
