from django import forms
from .models import KOT

class KOTForm(forms.ModelForm):
    class Meta:
        model = KOT
        fields = ['order', 'table_number', 'status']