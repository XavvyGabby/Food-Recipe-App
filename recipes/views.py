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

        # search title, ingredients, instructions
        recipes = Recipe.objects.filter(
            Q(title__icontains=query) |
            Q(ingredients__icontains=query) |
            Q(instructions__icontains=query)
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

# Delete recipe
@login_required
def delete_recipe(request, recipe_id):

    # find the recipe
    recipe = get_object_or_404(Recipe, id=recipe_id)

    # security check: only author can delete
    if recipe.author == request.user:
        recipe.delete()

    return redirect("profile")