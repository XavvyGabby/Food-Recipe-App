
from django.contrib.auth.models import User
from django.db import models
from django.dispatch import receiver
from django.db.models.signals import post_save
# ✅ PROFILE MODEL (TOP LEVEL)
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bookmarked_recipes = models.ManyToManyField("Recipe", blank=True)

    def __str__(self):
        return self.user.username

# ✅ RECIPE MODEL
class Recipe(models.Model):

    # name of the dish
    name = models.CharField(max_length=200)

    # image for the recipe
    image = models.ImageField(upload_to='recipes/', blank=True, null=True)

    # ingredients list
    ingredients = models.TextField()

    # cooking instructions
    instructions = models.TextField()

    # user who created the recipe
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

     # CATEGORY GROUPS
    CATEGORY_CHOICES = [

        ("Daily Recipes", "Daily Recipes"),
        ("Health & Diet", "Health & Diet"),
        ("Holidays", "Holidays"),

    ]

    # SUBCATEGORIES
    SUBCATEGORY_CHOICES = [

        # Daily
        ("Breakfast", "Breakfast"),
        ("Lunch", "Lunch"),
        ("Dinner", "Dinner"),
        ("Dessert", "Dessert"),
        ("Drinks", "Drinks"),

        # Health
        ("Keto", "Keto"),
        ("Vegetarian", "Vegetarian"),

        # Holidays
        ("Mothers Day", "Mother's Day"),
        ("New Year", "New Year"),

    ]



    # where the recipe will appear on the site
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    # subcategory
    subcategory = models.CharField(
        max_length=50,
        choices=SUBCATEGORY_CHOICES
    )

    # bookmark system
    bookmarked_by = models.ManyToManyField(
        User,
        related_name="bookmarked_recipes",
        blank=True
    )

    def __str__(self):
        return self.name

    
    
    @receiver(post_save, sender=User)
    def create_profile(sender, instance, created, **kwargs):
        if created:
            Profile.objects.create(user=instance)

        

    @receiver(post_save, sender=User)
    def save_profile(sender, instance, **kwargs):
        if hasattr(instance, 'profile'):
            instance.profile.save()

    
