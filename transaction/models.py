from django.db import models
from account.models import CustomUser
# Create your models here.


class Transaction(models.Model):
    from_user = models.ForeignKey(CustomUser,related_name='from_user', on_delete=models.CASCADE)
    to_user = models.ForeignKey(CustomUser, related_name='to_user',on_delete=models.CASCADE)
    amount = models.FloatField()