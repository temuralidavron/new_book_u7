from datetime import datetime, timedelta

from django.contrib.auth.models import AbstractUser
from django.db import models
import random

from django.utils.timezone import now


class Role(models.TextChoices):
    ADMIN=('Admin','admin')
    EDITOR=('Editor','editor')
    READER=('Reader','reader')
    MEMBER=('Member','member')


class CustomUser(AbstractUser):
    username = models.CharField(max_length=100, unique=True)
    phone = models.CharField(max_length=15,unique=True,blank=True,null=True)
    age = models.IntegerField(blank=True,null=True)
    role = models.CharField(choices=Role.choices,max_length=10,default=Role.READER)
    email = models.EmailField(unique=True)
    balance = models.FloatField(default=100000)

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = ["email"]





def random_number():
    number = random.randint(111111,999999)
    return str(number)


def checking_date():
    return datetime.now()+timedelta(minutes=2)
class Code(models.Model):
    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    code=models.CharField(max_length=6,default=random_number)
    verify_time=models.DateTimeField(default=checking_date)


class Profile(models.Model):
    user = models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to="profile/avatar",blank=True,null=True,default= 'avatar/avatar.jpg')
    bio = models.TextField(blank=True,null=True)
