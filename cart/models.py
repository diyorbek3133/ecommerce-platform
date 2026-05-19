from django.db import models
from user.models import User
from product.models import Product


class Cart(models.Model):
    owner = models.OneToOneField(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.owner.username
    
class CartItems(models.Model):
    cart = models.ForeignKey(Cart,on_delete=models.CASCADE,related_name="items")
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    amount = models.SmallIntegerField(default=1)


    def __str__(self):
        return self.cart.owner.username
    