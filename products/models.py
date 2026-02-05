from django.db import models

class ElectronicProduct(models.Model):

    product_id = models.CharField(max_length=50, unique=True)

    product_name = models.CharField(max_length=200)

    brand = models.CharField(max_length=100)

    CATEGORY_OPTIONS = (
        ("mobile", "Mobile"),
        ("laptop", "Laptop"),
        ("tv", "TV"),
        ("accessory", "Accessory"),
        ("appliance", "Appliance"),
    )

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_OPTIONS
    )

    price = models.PositiveIntegerField()

    warranty_period = models.PositiveIntegerField()

    stock_quantity = models.PositiveIntegerField()

    def __str__(self):
        return self.title