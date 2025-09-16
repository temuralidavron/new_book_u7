from django.contrib.auth.models import User
from django.db import models

from account.models import CustomUser
from common.models import BaseModel


class Author(BaseModel):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()


    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Book(BaseModel):
    title = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(decimal_places=5, max_digits=10)
    is_published = models.BooleanField(default=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    user=models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    image=models.ImageField(upload_to="book",blank=True,null=True)

    def __str__(self):
        return self.title
