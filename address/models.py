from django.db import models
from user.models import User


class City(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    name = models.CharField(max_length=20)

    def __str__(self):
        return str(self.city.name)
    

class PickupPoint(models.Model):
    city = models.ForeignKey(City,on_delete=models.CASCADE,related_name="picks")
    address = models.TextField()
    map_url = models.URLField()

    def __str__(self):
        return str(self.city.name)