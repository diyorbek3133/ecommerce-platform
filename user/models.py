from django.db import models
from django.contrib.auth.models import AbstractUser,UserManager
import uuid
from .validators import validate_password,validate_email
class User(AbstractUser):
    role_choice = [
        ("admin","Admin"),
        ("customer","Customer"),
        ("seller","Seller")

    ]
    id=models.UUIDField(primary_key=True,unique=True,default=uuid.uuid4,editable=False)
    username= models.CharField(unique=True)
    password = models.CharField(validators=[validate_password])
    role = models.CharField(
        max_length=20,
        choices=role_choice,
        default="customer"
    )

    def __str__(self):
        return self.email

