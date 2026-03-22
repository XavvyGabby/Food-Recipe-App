from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from recipes.forms import RecipeForm
from recipes.models import Recipe
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Case, IntegerField, When
from .models import Recipe
from django.contrib.auth import login


# Create your views here.
def home(request):

    recipes = Recipe.objects.all()

    categories = Recipe.objects.values_list('category', flat=True).distinct()

    return render(request, "home.html", {
        "recipes": recipes,
        "categories": categories,
    }) 

# Register funtions
def register(request):

    # if user submits the form
    if request.method == "POST":

        # create form with user data
        form = UserCreationForm(request.POST)

        # check if valid
        if form.is_valid():

            user = form.save()  # ✅ save user

            # 🔥 AUTO-LOGIN USER
            login(request, user)

            # 🚀 REDIRECT TO HOME (or "profile" if you prefer)
            return redirect("home")

    else:
        form = UserCreationForm()

    return render(request, "register.html", {"form": form})

# Bookmarking function
@login_required
def toggle_bookmark(request, recipe_id):

    recipe = get_object_or_404(Recipe, id=recipe_id)

    # toggle bookmark
    if request.user in recipe.bookmarked_by.all():

        recipe.bookmarked_by.remove(request.user)

        # show message when removed
        messages.success(request, "❌ Removed from bookmarks.")

    else:

        recipe.bookmarked_by.add(request.user)

        # show message when added
        messages.success(request, "✅ Recipe bookmarked!")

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

        recipes = Recipe.objects.filter(
            Q(name__icontains=query) |
            Q(author__username__icontains=query) 
        ).annotate(
            # 🎯 PRIORITY SYSTEM
            priority=Case(
                When(name__icontains=query, then=3),          # highest priority
                When(author__username__icontains=query, then=2),
                When(ingredients__icontains=query, then=1),
                When(instructions__icontains=query, then=0),  # lowest
                default=0,
                output_field=IntegerField(),
            )
        ).order_by('-priority')  # 🔥 sort by best match first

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

# Recipe detail page if bookmarked or not
def recipe_detail(request, recipe_id):
    recipe = get_object_or_404(Recipe, id=recipe_id)

    is_bookmarked = False

    if request.user.is_authenticated:
        is_bookmarked = request.user in recipe.bookmarked_by.all()

    return render(request, "recipe_detail.html", {
        "recipe": recipe,
        "is_bookmarked": is_bookmarked,
    })

# Category page view
def category_recipes(request, subcategory):

    # Convert URL slug to proper format
    formatted_subcategory = subcategory.replace("-", " ").title()

    recipes = Recipe.objects.filter(subcategory=formatted_subcategory)

    return render(request, "recipe_category.html", {
        "title": f"{formatted_subcategory} Recipes",
        "recipes": recipes
    })

# Daily Recipes
def breakfast_recipes(request):

    recipes = Recipe.objects.filter(subcategory="Breakfast")

    return render(request, "recipe_category.html", {
        "title": "Breakfast Recipes",
        "recipes": recipes
    })

def lunch_recipes(request):

    recipes = Recipe.objects.filter(subcategory="Lunch")

    return render(request, "recipe_category.html", {
        "title": "Lunch Recipes",
        "recipes": recipes
    })

def dinner_recipes(request):
    recipes = Recipe.objects.filter(subcategory="Dinner")

    return render(request, "recipe_category.html", {
        "title": "Dinner Recipes",
        "recipes": recipes
    })

def dessert_recipes(request):

    recipes = Recipe.objects.filter(subcategory="Dessert")

    return render(request, "recipe_category.html", {
        "title": "Dessert Recipes",
        "recipes": recipes
    })


def drink_recipes(request):

    recipes = Recipe.objects.filter(subcategory="Drinks")

    return render(request, "recipe_category.html", {
        "title": "Drink Recipes",
        "recipes": recipes
    })

# health & diet recipes
def keto_recipes(request):

    recipes = Recipe.objects.filter(subcategory="Keto")

    return render(request, "recipe_category.html", {
        "title": "Keto Recipes",
        "recipes": recipes
    })


def vegetarian_recipes(request):

    recipes = Recipe.objects.filter(subcategory="Vegetarian")

    return render(request, "recipe_category.html", {
        "title": "Vegetarian Recipes",
        "recipes": recipes
    })

# holiday recipes
def mothers_day_recipes(request):

    recipes = Recipe.objects.filter(subcategory="Mothers Day")

    return render(request, "recipe_category.html", {
        "title": "Mother's Day Recipes",
        "recipes": recipes
    })


def new_year_recipes(request):

    recipes = Recipe.objects.filter(subcategory="New Year")

    return render(request, "recipe_category.html", {
        "title": "New Year Recipes",
        "recipes": recipes
    })