from django.urls import path
from . import views



urlpatterns = [
    path('', views.home, name='home'),

    # Daily recipes
    path("recipes/breakfast/", views.breakfast_recipes, name="breakfast_recipes"),
    path("recipes/lunch/", views.lunch_recipes, name="lunch_recipes"),
    path("recipes/dinner/", views.dinner_recipes, name="dinner_recipes"),
    path("recipes/dessert/", views.dessert_recipes, name="dessert_recipes"),
    path("recipes/drinks/", views.drink_recipes, name="drink_recipes"),

    # Health & Diet
    path("recipes/keto/", views.keto_recipes, name="keto_recipes"),
    path("recipes/vegetarian/", views.vegetarian_recipes, name="vegetarian_recipes"),

    # Holiday recipes
    path("recipes/mothers-day/", views.mothers_day_recipes, name="mothers_day_recipes"),
    path("recipes/new-year/", views.new_year_recipes, name="new_year_recipes"),


    # Register page
    path("register/", views.register, name="register"),

    # Bookmark toggle
    path(
    "bookmark/<int:recipe_id>/",
    views.toggle_bookmark,
    name="toggle_bookmark"),

    path(
    "bookmarks/",
    views.bookmarked_recipes,
    name="bookmarks"),

    path("search/", views.search_recipes, name="search"),

    #Profile page
    path("profile/", views.profile, name="profile"),

    #add recipe page
    path("add-recipe/", views.add_recipe, name="add_recipe"),

    # Delete recipe
    path("delete-recipe/<int:recipe_id>/", views.delete_recipe, name="delete_recipe"),

    # Edit recipe
    path(
        "edit-recipe/<int:recipe_id>/",
        views.edit_recipe,
        name="edit_recipe"
    ),

    #Recipe detail page
    path("recipe/<int:recipe_id>/", views.recipe_detail, name="recipe_detail"),

    # Category pages (Breakfast, Lunch, Dinner, Health, Holidays)
    path(
    "category/<str:category_name>/",
    views.category_recipes,
    name="category_recipes"
    ),

    



]