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
from django.forms import ValidationError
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

class Order_request(models.Model):
	customer = models.CharField(max_length=100)
	date_ordered = models.DateTimeField(auto_now_add=True)
	total = models.FloatField(max_length=15,null=True, blank=True)
	phone = models.CharField(max_length=15, blank=True, null=True)
	email = models.CharField(max_length=15, blank=True, null=True)
	items = models.CharField(max_length=255)
	order_total = models.CharField(max_length=15)
	
	def __str__(self):
		return str(self.customer)

	class Meta:
		verbose_name = "Order Request"
		verbose_name_plural = "Order Requests"
		
	'''@property
	def shipping(self):
		orderitems = self.orderitem_set.all()
		return shipping'''

		
class Slides(models.Model):
	title = models.CharField(max_length=90, blank=True, null=True)
	subtitle = models.CharField(max_length=200, blank=True, null=True)
	image = models.ImageField(null=True, blank=True)
	meta_description = models.TextField()
	meta_keywords = models.TextField()
	meta_title = models.TextField()

	class Meta:
		verbose_name = "Slide"
		verbose_name_plural = "Slides"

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
	
	class Meta:
		verbose_name = "About page"
		verbose_name_plural = "About Page"
	
	@property
	def ImageURL(self):
		try:
			url = self.image.url
		except:
			url = ''
		return url

class Footer(models.Model):
	short_company_description = models.TextField(max_length=40)
	email = models.CharField(max_length=60)
	address = models.CharField(max_length=100)
	phone = models.CharField(max_length=40)
	footer_logo_image = models.ImageField(null=True, blank=True)
	facebook_link = models.CharField(max_length=250)
	instagram_link = models.CharField(max_length=250)
	linkedn_link = models.CharField(max_length=250)

	def save(self, *args, **kwargs):
		if not self.pk and Footer.objects.exists():
			raise ValidationError('There can only be only one Footer')
		return super(Footer, self).save(*args, **kwargs)

	def __str__(self):
		return self.short_company_description
	
	@property
	def ImageURL(self):
		try:
			url = self.footer_logo_image.url
		except:
			url = ''
		return url

	class Meta:
		verbose_name = "Footer"
		verbose_name_plural = "Footer"