from django.shortcuts import get_object_or_404, redirect, render
from recipes.forms import RecipeForm
from recipes.models import Recipe
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Recipe

# Create your views here.
def home(request):

    recipes = Recipe.objects.all()

    return render(request, "home.html", {
        "recipes": recipes
    }) 

# Register funtions
def register(request):

    # if user submits the form
    if request.method == "POST":

        # create form with user data
        form = UserCreationForm(request.POST)

        # check if valid
        if form.is_valid():
            form.save()  # saves new user
            return redirect("login")  # send user to login page

    else:
        form = UserCreationForm()

    return render(request, "register.html", {"form": form})

# Bookmarking function
@login_required
def toggle_bookmark(request, recipe_id):

    # get recipe
    recipe = get_object_or_404(Recipe, id=recipe_id)

    # check if user already bookmarked
    if request.user in recipe.bookmarked_by.all():

        # remove bookmark
        recipe.bookmarked_by.remove(request.user)

    else:

        # add bookmark
        recipe.bookmarked_by.add(request.user)

    return redirect("recipe_detail", recipe_id=recipe.id)

@login_required
def bookmarked_recipes(request):

    # get recipes saved by user
    recipes = request.user.bookmarked_recipes.all()

    return render(
        request,
        "bookmarks.html",
        {"recipes": recipes}
    )

# search function
def search_recipes(request):

    query = request.GET.get("q")

    recipes = []

    if query:

        # search recipe name, ingredients, instructions and chef username
        recipes = Recipe.objects.filter(
            Q(name__icontains=query) |
            Q(ingredients__icontains=query) |
            Q(instructions__icontains=query) |
            Q(author__username__icontains=query)
        )

    return render(
        request,
        "search_results.html",
        {
            "recipes": recipes,
            "query": query
        }
    )

# Profile page
@login_required
def profile(request):

    # recipes created by the user
    user_recipes = Recipe.objects.filter(author=request.user)

    # recipes bookmarked by the user
    saved_recipes = request.user.bookmarked_recipes.all()

    return render(
        request,
        "profile.html",
        {
            "user_recipes": user_recipes,
            "saved_recipes": saved_recipes
        }
    )

# Recipe detail page
@login_required
def add_recipe(request):

    if request.method == "POST":

        # create form with submitted data
        form = RecipeForm(request.POST, request.FILES)

        if form.is_valid():

            # create recipe object but don't save yet
            recipe = form.save(commit=False)

            # attach logged-in user as author
            recipe.author = request.user

            # save recipe to database
            recipe.save()

            return redirect("profile")

    else:
        form = RecipeForm()

    return render(
        request,
        "add_recipe.html",
        {"form": form}
    )

# Edit recipe
@login_required
def edit_recipe(request, recipe_id):

    # get the recipe or show 404
    recipe = get_object_or_404(Recipe, id=recipe_id)

    # security check: only the author can edit
    if recipe.author != request.user:
        return redirect("profile")

    if request.method == "POST":

        # populate form with existing recipe
        form = RecipeForm(request.POST, request.FILES, instance=recipe)

        if form.is_valid():

            # save the updated recipe
            form.save()

            return redirect("recipe_detail", recipe_id=recipe.id)

    else:

        # load existing data into form
        form = RecipeForm(instance=recipe)

    return render(
        request,
        "edit_recipe.html",
        {"form": form}
    )

# Delete recipe
@login_required
def delete_recipe(request, recipe_id):

    # find the recipe
    recipe = get_object_or_404(Recipe, id=recipe_id)

    # security check: only author can delete
    if recipe.author == request.user:
        recipe.delete()

    return redirect("profile")

# Recipe detail page appeared in urls.py but not in views.py, so I added it here. It shows the details of a single recipe and whether the user has bookmarked it or not.
def recipe_detail(request, recipe_id):

    # get the recipe or return 404
    recipe = get_object_or_404(Recipe, id=recipe_id)

    # check if user has bookmarked this recipe
    is_bookmarked = False
    if request.user.is_authenticated:
        is_bookmarked = request.user in recipe.bookmarked_by.all()

    return render(
        request,
        "recipe_detail.html",
        {
            "recipe": recipe,
            "is_bookmarked": is_bookmarked
        }
    )

# Category page view
def category_recipes(request, category_name):

    """
    Displays recipes that belong to a specific category.
    The category_name comes from the URL.
    """

    recipes = Recipe.objects.filter(category=category_name)

    return render(
        request,
        "category_recipes.html",
        {
            "recipes": recipes,
            "category": category_name
        }
    )

# Daily Recipes
def breakfast_recipes(request):

    recipes = Recipe.objects.filter(category="Breakfast")

    return render(request, "recipe_category.html", {
        "title": "Breakfast Recipes",
        "recipes": recipes
    })

def lunch_recipes(request):

    recipes = Recipe.objects.filter(category="Lunch")

    return render(request, "recipe_category.html", {
        "title": "Lunch Recipes",
        "recipes": recipes
    })

def dinner_recipes(request):
    recipes = Recipe.objects.filter(category="Dinner")

    return render(request, "recipe_category.html", {
        "title": "Dinner Recipes",
        "recipes": recipes
    })

def dessert_recipes(request):

    recipes = Recipe.objects.filter(category="Dessert")

    return render(request, "recipe_category.html", {
        "title": "Dessert Recipes",
        "recipes": recipes
    })


def drink_recipes(request):

    recipes = Recipe.objects.filter(category="Drinks")

    return render(request, "recipe_category.html", {
        "title": "Drink Recipes",
        "recipes": recipes
    })

# health & diet recipes
def keto_recipes(request):

    recipes = Recipe.objects.filter(category="Keto")

    return render(request, "recipe_category.html", {
        "title": "Keto Recipes",
        "recipes": recipes
    })


def vegetarian_recipes(request):

    recipes = Recipe.objects.filter(category="Vegetarian")

    return render(request, "recipe_category.html", {
        "title": "Vegetarian Recipes",
        "recipes": recipes
    })

# holiday recipes
def mothers_day_recipes(request):

    recipes = Recipe.objects.filter(category="Mothers Day")

    return render(request, "recipe_category.html", {
        "title": "Mother's Day Recipes",
        "recipes": recipes
    })


def new_year_recipes(request):

    recipes = Recipe.objects.filter(category="New Year")

    return render(request, "recipe_category.html", {
        "title": "New Year Recipes",
        "recipes": recipes
    })