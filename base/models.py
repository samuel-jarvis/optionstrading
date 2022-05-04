# from django.contrib.auth.models import User
from django.conf import settings
from django.contrib.auth import get_user_model
from datetime import datetime
from django.contrib.auth.models import AbstractUser
from django.db import models
# User = get_user_model()

# Create your models here.

class Contact(models.Model):
  name = models.CharField(max_length=100, blank=True)
  email = models.CharField(max_length=300, blank=True)
  message = models.TextField(max_length=1000, blank=True)
  subject = models.CharField(max_length=1000, blank=True)

  def __str__(self): 
    return self.name 


class CustomUser(AbstractUser):
  phone = models.CharField(max_length=100, blank=True)
  country = models.CharField(max_length=100, blank=True)

  class Meta:
    abstract = False


class Withdrawals(models.Model):
  amount = models.CharField(max_length=100, blank=True)
  address = models.CharField(max_length=400, blank=True)
  username = models.CharField(max_length=100, blank=True)
  tag = models.CharField(max_length=100, blank=True, null=True, default="none")
  cdeposit = models.CharField(max_length=100, blank=True, null=True, default="none")
  wpin = models.CharField(max_length=100, blank=True, null=True, default="none")

  def __str__(self):
    return self.username 

class Balance(models.Model):
  user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
  bitcoin = models.IntegerField(blank=True, default='0',)
  ethereum = models.IntegerField(blank=True, default='0',)
  litecoin = models.IntegerField(blank=True, default='0',)
  usdt = models.IntegerField(blank=True, default='0',)
  xrp = models.IntegerField(blank=True, default='0',)
  doge = models.IntegerField(blank=True, default='0',)
  bnb = models.IntegerField(blank=True, default='0',)
  total = models.IntegerField(blank=True, default='0',)
  referrals = models.IntegerField(blank=True, default='0',)
  verified = models.BooleanField(default=False)
  username = models.CharField(max_length=100, blank=True, default='input user detail')

  def __str__(self): 
    return self.username


STATUS_CHOICES = (
  ('pending', 'pending'), 
  ('success', 'success'),
  ('failed', 'failed'),
  ('Comm. Deposit Required', 'Comm. Deposit Required'),
  ('Withd. Pin Required', 'Withd. Pin Required')
)

TRANS_TYPE = (
  ('Withdrawal', 'Withdrawal'),
  ('Deposit', 'Deposit')
)
class Transaction(models.Model):
  user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
  sn = models.IntegerField(blank=True)
  amount = models.CharField(max_length=100)
  transaction_type = models.CharField(max_length=100, choices=TRANS_TYPE)
  deposit_date = models.DateTimeField(default=datetime.now, blank=True)
  currency = models.CharField(max_length=100)
  status = models.CharField(max_length=100, default='pending', choices=STATUS_CHOICES, blank=True)
  name = models.CharField(max_length=100, default = "")
  
  def __str__(self):
    return self.name