from django.db import models
from user.models import User
from django.core.validators import MinValueValidator,MaxValueValidator


class Category(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="category")
    image = models.ImageField(upload_to="category/",null=True)
    name = models.CharField(max_length=40)

    def __str__(self):
        return self.name
    


class Product(models.Model):
    customer = models.ForeignKey(User,on_delete=models.CASCADE,related_name="product")
    category = models.ForeignKey(Category,on_delete=models.CASCADE,null=True)
    image = models.ImageField(upload_to="product/")
    name = models.CharField(max_length=40)
    price = models.DecimalField(decimal_places=2,max_digits=10)
    description = models.TextField(blank=True,null=True)
    stock = models.PositiveIntegerField(validators=[MinValueValidator(1),MaxValueValidator(1000)])

    def __str__(self):
        return self.name


