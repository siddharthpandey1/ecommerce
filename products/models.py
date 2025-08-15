from django.db import models

# Create your models here.
class Products(models.Model):
    product_name=models.CharField(max_length=101)
    product_description=models.TextField()
    product_image=models.ImageField(upload_to="product")
    product_price=models.DecimalField(max_digits=10 ,decimal_places=2)
    product_stock=models.PositiveIntegerField(default=0)
