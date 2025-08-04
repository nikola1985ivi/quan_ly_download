from django import forms
from .models import SoftwareProject

class SoftwareForm(forms.ModelForm):
    class Meta:
        model = SoftwareProject
        fields = ['name', 'file']
