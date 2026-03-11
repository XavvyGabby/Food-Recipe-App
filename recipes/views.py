from django.shortcuts import get_object_or_404, render
from recipes.models import Recipe
# Create your views here.
def home(request):

    recipes = Recipe.objects.all()

    return render(request, "home.html", {
        "recipes": recipes
    }) 
