from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class CustomUser(AbstractUser):
    username = models.CharField(max_length=50,unique=True)
    email = models.EmailField(unique=True)

    ROLE_CHOICE = (
        ('admin','Admin'),
        ('buyer','Buyer'),
    )
    role = models.CharField(max_length=50,choices=ROLE_CHOICE,default='buyer')

class Restaurants(models.Model):
    TIME_SLOTS = (
        ('11:00am','11:00'),
        ('04:00pm','04:00'),
        ('08:00pm','08:00'),
        ('10:00pm','10:00')
    )
    Rimage = models.ImageField(null=True,upload_to='restarant')
    title = models.CharField(max_length=50,null=True)
    des = models.TextField(blank=True)
    times = models.CharField(choices=TIME_SLOTS,default='11:00am')

    def __str__(self):
        return self.title
    
class Menu(models.Model):
    restau = models.ForeignKey(Restaurants,on_delete=models.CASCADE)
    item = models.CharField(max_length=50,null=True)
    desc = models.TextField(null=True)
    price = models.IntegerField(null=True)
    flavour = models.CharField(null=True)
    Mimage = models.ImageField(null=True,upload_to='menu')

    def __str__(self):
        return self.item
    
class Booking(models.Model):
    booking_status = (
        ('pending','pending'),
        ('approved','approved'),
        ('rejected','rejected')
    )
    status = models.CharField(null=True,choices=booking_status,default='pending')
    customer = models.ForeignKey(CustomUser,on_delete=models.CASCADE,related_name='customet_data')
    restaurant = models.ForeignKey(Restaurants,on_delete=models.CASCADE,related_name='restaurant_data')
    TIMES = (
        ('04:00pm','04:00pm'),
        ('05:00pm','05:00pm'),
        ('06:00pm','06:00pm'),
        ('07:00pm','07:00pm'),
        ('08:00pm','08:00pm')
    )
    available_time_slote = models.CharField(null=True,choices=TIMES,default='04:00pm')
    DINING_SLOT = (
        ('fine dining','fine dining'),
        ('casual dining','casual dining'),
        ('quick service','quick service')
    )
    available_dine_slote = models.CharField(null=True,choices=DINING_SLOT,default='fine dining')
    notes = models.TextField(null=True)
    date = models.DateField(null=True)




    
