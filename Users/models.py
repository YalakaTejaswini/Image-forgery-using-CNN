from django.db import models

# Create your models here.

class UserRegister(models.Model):
    name=models.CharField(max_length=50)
    username=models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    city = models.CharField(max_length=30)
    locality=models.CharField(max_length=30)
    email = models.EmailField()
    mobile_no =models.CharField(max_length=10)
    status = models.CharField(max_length=15)
    
    def __str__(self):
        return self.name

    
class image_upload(models.Model):
    image = models.ImageField(upload_to='')
    
    def __str__(self):
        return self.image
