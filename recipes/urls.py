from django.urls import path
from . import views



urlpatterns = [
    path('', views.home, name='home'),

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

    #Recipe detail page
    path("recipe/<int:recipe_id>/", views.recipe_detail, name="recipe_detail"),

    # Category pages (Breakfast, Lunch, Dinner, Health, Holidays)
    path(
    "category/<str:category_name>/",
    views.category_recipes,
    name="category_recipes"
    ),

    



]