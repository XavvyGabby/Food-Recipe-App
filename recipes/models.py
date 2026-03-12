from django.contrib.auth.models import User
from django.db import models
class Recipe(models.Model):

    # name of the dish
    name = models.CharField(max_length=200)

    # image for the recipe
    image = models.ImageField(upload_to='recipes/')

    # ingredients list
    ingredients = models.TextField()

    # cooking instructions
    instructions = models.TextField()

    # user who created the recipe
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    # category choices
    CATEGORY_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('health', 'Health & Diet'),
        ('holiday', 'Holidays'),
    ]

    # where the recipe will appear on the site
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )

    # bookmark system
    bookmarked_by = models.ManyToManyField(
        User,
        related_name="bookmarked_recipes",
        blank=True
    )

    def __str__(self):
        return self.name
