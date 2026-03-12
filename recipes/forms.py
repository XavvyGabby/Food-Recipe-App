from django import forms
from .models import Recipe

class RecipeForm(forms.ModelForm):

    class Meta:

        # connect form to Recipe model
        model = Recipe

        # fields users must fill in
        fields = [
            'name',
            'image',
            'ingredients',
            'instructions',
            'category'
        ]