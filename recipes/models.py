from django.db import models
# Create your models here.

class Recipe(models.Model):

    name = models.CharField(max_length=200)

    chef = models.CharField(max_length=200)

    rating = models.FloatField()

    image = models.ImageField(upload_to='recipes/')

    ingredients = models.TextField()

    instructions = models.TextField()

    rank = models.IntegerField()

    def __str__(self):
        return self.name
