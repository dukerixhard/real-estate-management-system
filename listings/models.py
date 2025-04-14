from django.db import models
from django.utils.translation import gettext_lazy as _

# Create your models here.
class Realtor(models.Model):
    name = models.CharField(max_length=150)
    mobile = models.CharField(max_length=13)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name
    

class Listing(models.Model):

    SALE_TYPE_CHOICES = [
        ('for_sale', 'For Sale'),
        ('for_rent', 'For Rent'),
    ]
        

    HOME_TYPE_CHOICES = [
        ('house', 'House'),
        ('condo', 'Condo'),
        ('apartment', 'Apartment'),
        ('townhouse', 'Townhouse'),
    ]
      

    realtor = models.ForeignKey(Realtor, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    address =  models.CharField(max_length=100)
    description =  models.TextField(max_length=100)
    price = models.IntegerField()
    city =  models.CharField(max_length=100)
    bedrooms =  models.IntegerField()
    bathrooms =  models.IntegerField()
    acre =  models.IntegerField()
    image =  models.ImageField(upload_to='static/images')
    saletype = models.CharField(max_length=10, choices=SALE_TYPE_CHOICES, default='for_sale')
    hometype = models.CharField(max_length=10, choices=HOME_TYPE_CHOICES, default='house')
    list_date =  models.DateTimeField(auto_now_add=True, null=True)
    is_published = models.DateTimeField(auto_now=True)
    is_featured = models.BooleanField(null=True)
    

    def __str__(self):
        return self.title
    
