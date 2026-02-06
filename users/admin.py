from django.contrib import admin

from .models import  *

admin.site.register([User, EmailCode, WishList, Cart, Order, OrderItem])
