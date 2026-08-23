from django import forms
from .models import Profile

class Profile_file(forms.ModelForm):
    class Meta:
        model=Profile
        fields=['name','image']