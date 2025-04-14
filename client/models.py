from django.db import models
from datetime import datetime


from django.contrib.auth.models import User

# Create your models here.
class Inquirie(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    mobile = models.IntegerField()
    listing = models.CharField(max_length=200, blank=True, null=True)    
    listing_id = models.IntegerField(null=True)
    user_id = models.IntegerField(blank=True, null=True)
    message = models.TextField(blank=True)
    message_response  = models.TextField(blank=True, null=True)
    contact_date = models.DateTimeField(default=datetime.now)
    
    def __str__(self):
        return self.name
    
class Offer(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    price = models.IntegerField()
    listing = models.CharField(max_length=200, blank=True, null=True)    
    listing_id = models.IntegerField(null=True)
    user_id = models.IntegerField(blank=True, null=True)
    message = models.TextField(blank=True)
    message_response  = models.TextField(blank=True, null=True)
    contact_date = models.DateTimeField(default=datetime.now)
    
    def __str__(self):
        return self.name
    
class PropertyBought(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()

    price = models.IntegerField()
    listing = models.CharField(max_length=200, blank=True, null=True)    
    listing_id = models.IntegerField(null=True)
    user_id = models.IntegerField(blank=True, null=True)
    is_sold = models.BooleanField(default=False)
    contact_date = models.DateTimeField(default=datetime.now)
    
    def __str__(self):
        return self.name

class Message(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
    subject = models.CharField(max_length=255)
    body = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    reply_message = models.TextField(blank=True)


# class Message(models.Model):
#     sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
#     receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
#     subject = models.CharField(max_length=255)
#     body = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)
#     replied_to = models.ForeignKey('self', blank=True, null=True, on_delete=models.CASCADE, related_name='replies')

#     def __str__(self):
#         return f"From: {self.sender} - To: {self.receiver.username} - Subject: {self.subject}"
