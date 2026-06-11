from django.db import models

# Create your models here.

class Details(models.Model):
    name=models.CharField(max_length=150 , null=True)
    number=models.CharField(max_length=150 ,null=True)
    email=models.EmailField()
    message=models.TextField()

class Category(models.Model):
    title=models.CharField(max_length=200)
    image =models.ImageField(upload_to="momo_items" , null=True)

    def __str__(self):
        return self.title

class Momo(models.Model):
    title=models.CharField(max_length=200)
    category=models.ForeignKey(Category, on_delete=models.CASCADE ,related_name="items")
    desc=models.TextField()
    image=models.ImageField(upload_to="momo_image")
    price=models.DecimalField(max_digits=6 ,decimal_places=2)
    created_at=models.DateTimeField(auto_now=True ,null=True)

    def __str__(self):
        return self.title
    
    



