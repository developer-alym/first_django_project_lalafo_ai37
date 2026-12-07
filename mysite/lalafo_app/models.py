from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class Category(models.Model):
    category_name = models.CharField(max_length=32)
    category_image = models.ImageField()

    def __str__(self) -> str:
        return self.category_name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=32)
    product_image = models.ImageField()
    description = models.TextField()
    price = models.PositiveIntegerField(default=0)
    owner = models.CharField(max_length=32)
    phone_number = PhoneNumberField(region='KG', default='+996')
    address = models.TextField()

    def __str__(self) -> str:
        return f'Category: {self.category}, Product Name: {self.product_name}'
