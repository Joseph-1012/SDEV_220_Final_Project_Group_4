from django import forms
from .models import Profile

class ProfileMaker(forms.ModelForm):
    
    
    class Meta:
        model = Profile
        fields = ('userName', 'description')
