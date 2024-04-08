import re
from dataclasses import field
from datetime import datetime
from email.mime import image
from sqlite3 import Timestamp
from tabnanny import verbose
from tokenize import blank_re
from turtle import title
from unicodedata import category

from ckeditor.fields import RichTextField
from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone


# Create your models here.
class Products(models.Model):

    def __self__(self):
        return self.title
    title = models.CharField(max_length=200)
    price = models.FloatField()
    discount_price = models.DecimalField(max_digits=7,decimal_places=2)
    category = models.CharField(max_length=200, blank=True, null=True)
    description = models.TextField()
    image = models.ImageField(null=True, blank=True)
    #in_stock = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Product"
        verbose_name_plural = "Products"

	
    @property
    def imageURL(self):
        try:
            url= self.image.url
        except:
            url = ''
        return url


class Customer(models.Model):
    user = models.OneToOneField(User, blank=True,null=True, on_delete=models.CASCADE)
    name = models.CharField(max_length=200, null=True)
    email = models.CharField(max_length=200)

    def __str__(self):
        return str(self.name)



class Order(models.Model):
	customer = models.ForeignKey(Customer, on_delete=models.CASCADE, null=True, blank=True)
	date_ordered = models.DateTimeField(auto_now_add=True)
	complete = models.BooleanField(default=False)
	transaction_id = models.CharField(max_length=100, null=True)
	total = models.FloatField(max_length=15,null=True, blank=True)
	shipping = models.CharField(max_length=50, blank=True, null=True)
	phone = models.CharField(max_length=15, blank=True, null=True)
	date_ordered = models.DateTimeField(auto_now_add=True)
	delivery = models.CharField(max_length=200, default="3-20 business days", blank=True, null=True)
	def __str__(self):
		return str(self.id)
		
	'''@property
	def shipping(self):
		orderitems = self.orderitem_set.all()
		return shipping'''

	@property
	def get_cart_total(self):
		orderitems = self.orderitem_set.all()
		total = sum([item.get_total for item in orderitems])
		return total 

	@property
	def get_cart_items(self):
		orderitems = self.orderitem_set.all()
		total = sum([item.quantity for item in orderitems])
		return total
		
	def order_del(request):
		days = timezone.now() - datetime.timedelta(days=7)
		if Order.objects.filter(date_ordered=days) & Order.complete==False:
			Order.delete()
		
class OrderItem(models.Model):
	product = models.ForeignKey(Products, on_delete=models.SET_NULL, null=True)
	order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True)
	quantity = models.IntegerField(default=0, null=True, blank=True)
	date_added = models.DateTimeField(auto_now_add=True)

	@property
	def get_total(self):
		total = self.product.price * self.quantity
		return total



class Slides(models.Model):
	title = models.CharField(max_length=90, blank=True, null=True)
	subtitle = models.CharField(max_length=200, blank=True, null=True)
	image = models.ImageField(null=True, blank=True)
	meta_description = models.TextField()
	meta_keywords = models.TextField()
	meta_title = models.TextField()

	@property
	def imageURL(self):
		try:
			url = self.image.url
		except:
			url = ''
		return url
class Blog(models.Model):
	title = models.CharField(max_length=30)
	image = models.ImageField(null=True, blank=True)
	content = RichTextField()
	category = models.CharField(max_length=30, default="sauce")
	tags = models.TextField()
	meta_description = models.TextField()
	meta_keywords = models.TextField()
	meta_title = models.TextField()
	

	def __str__(self):
		return self.title
	
	@property
	def ImageURL(self):
		try:
			url = self.image.url
		except:
			url = ''
		return url
class About(models.Model):
	short_description = models.TextField()
	description = models.TextField()
	image = models.ImageField(null=True, blank=True)
	meta_description = models.TextField()
	meta_keywords = models.TextField()
	meta_title = models.TextField()

	def __str__(self):
		return self.short_description
	
	@property
	def ImageURL(self):
		try:
			url = self.image.url
		except:
			url = ''
		return url