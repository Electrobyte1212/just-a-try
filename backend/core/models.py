from django.db import models

# Create your models here.
class record(models.Model):
     username=models.CharField(max_length=1000)
     password=models.CharField(max_length=10)
     conf_pass=models.CharField(max_length=10)


class reservation(models.Model):
     fullname=models.CharField(max_length=20)
     email=models.EmailField(null=True)
     date=models.DateField(null=True)
     time=models.TimeField(null=True)
     guests=models.IntegerField(null=True)
     special_request=models.CharField(max_length=1000)

class Product(models.Model):
     name=models.CharField(max_length=100)
     price=models.IntegerField()
     image=models.ImageField(upload_to='products/',null=True,blank=True)
     description=models.TextField(max_length=100)


class cart_items(models.Model):
     name=models.CharField(max_length=100)
     price=models.IntegerField()
     image=models.ImageField(upload_to='products/',null=True,blank=True)
     
     

