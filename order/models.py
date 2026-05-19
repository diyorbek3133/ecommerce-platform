from django.db import models
from user.models import User
from .validations import phone_validator
from product.models import Product
from address.models import City,PickupPoint
class Order(models.Model):
    order_status =[
        ("p","Yig'ilyapdi"),
        ("w","Yo'lda"),
        ("a","Topshirish punktiga yetib keldi"),
        ("d","Topshirildi"),
        ("c","CANCELED")
    ]
    payment_status = [
        ("paid","PAID"),
        ("unpaid","UNPAID"),
        ("refund", "REFUND")
    ]
    
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="orders")

    city = models.ForeignKey(City,on_delete=models.CASCADE)
    pickupoint = models.ForeignKey(PickupPoint,on_delete=models.CASCADE)
    phone = models.CharField(max_length=20,validators=[phone_validator])
    status = models.CharField(max_length=1,choices=order_status,default="p")
    price = models.DecimalField(max_digits=10,decimal_places=2,null=True)
    payment = models.CharField(max_length=20,choices=payment_status,default="unpaid")
    created_at = models.DateTimeField(auto_now_add=True)
    


class OrderItems(models.Model):
   
    order = models.ForeignKey(Order,on_delete=models.CASCADE,related_name="items")
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    amount = models.SmallIntegerField()

    def __str__(self):
        return str(self.order.user.username)

    