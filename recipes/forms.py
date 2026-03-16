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
            'category',
            'subcategory'
        ]

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
            'ingredients': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'instructions': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'subcategory': forms.Select(attrs={'class': 'form-control'}),
        }