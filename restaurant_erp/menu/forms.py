from django import forms
from .models import MenuCategory, MenuItem, Recipe

class MenuCategoryForm(forms.ModelForm):
    class Meta:
        model = MenuCategory
        fields = ['name']

class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ['category', 'name', 'price', 'description', 'is_available']

class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['item', 'ingredients', 'instructions']