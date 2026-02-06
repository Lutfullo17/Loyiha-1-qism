from django.db import models
from django.contrib.auth.models import AbstractUser
from products.models import Product
from django.utils import timezone
from django.conf import settings
from datetime import timedelta

class User(AbstractUser):
    phone = models.CharField(max_length=13, null=True, blank=True)
    email = models.EmailField(unique=True)
    image =models.ImageField(upload_to="user_images/", null=True, blank=True)
    address = models.CharField(max_length=50, null=True, blank=True)
    age = models.IntegerField(null=True, blank=True)



    def __str__(self):
        return self.username


class WishList(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE, related_name='wishlist')
    product = models.ForeignKey(Product ,on_delete=models.CASCADE, related_name='wishlists')


class EmailCode(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='email_codes')
    code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_activated = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.pk:
            self.expires_at = timezone.now() + timedelta(minutes=2)
        super().save(*args, **kwargs)


class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cart')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='cart_items')
    quantity = models.IntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    def save(self, *args, **kwargs):
        if self.product.precent > 0:
            self.total_price = self.product.discount_price * self.quantity
        else:
            self.total_price = self.product.price * self.quantity

        super().save(*args, **kwargs)

    def __str__(self):
        return self.product.title


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    created_at = models.DateTimeField(auto_now_add=True)


class OrderItem(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='orders')
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_items')
    quantity = models.IntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.order.user.username} -> {self.product.title}"



