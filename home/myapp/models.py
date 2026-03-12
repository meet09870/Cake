from django.db import models

# Create your models here.
class Contact(models.Model):
    Name = models.CharField(max_length=122)
    Email = models.CharField(max_length=122)
    meassage = models.CharField(max_length=122)
    subject = models.TextField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.Name

class Blog(models.Model):
    Productname = models.CharField(max_length=122)
    image = models.ImageField(upload_to='blogpost/', null=True, blank=True)
    content= models.CharField(max_length=122)
    des = models.CharField(max_length=122)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.Productname
    
class Products(models.Model):
    Productname = models.CharField(max_length=122)
    image = models.ImageField(upload_to='cakeproduct/', null=True, blank=True)
    des = models.CharField(max_length=122)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.Productname

