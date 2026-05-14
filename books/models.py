from django.db import models

class Book(models.Model):

    title = models.CharField(max_length=255)

    author = models.CharField(max_length=255)

    genre = models.CharField(max_length=100)

    isbn = models.CharField(max_length=50, unique=True)

    price = models.DecimalField(max_digits=10, decimal_places=2)

    description = models.TextField()

    stock_quantity = models.IntegerField()

    image_url = models.URLField()

    def __str__(self):
        return self.title