from django.db import models

# Create your models here.

class New(models.Model):
    name=models.CharField(max_length=300)
    price=models.FloatField(max_length=400)
    stock=models.IntegerField(max_length=300)
    image=models.CharField(max_length=3000)


