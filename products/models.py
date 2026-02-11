from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=255)
    article = models.CharField(max_length=50, unique=True)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    color = models.CharField(max_length=50)
    memory = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.title} - {self.article}"
