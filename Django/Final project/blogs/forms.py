from django import forms
from .models import Profile, Tags

class ProfileMaker(forms.ModelForm):
    
    
    class Meta:
        model = Profile
        fields = ('userName', 'description', 'tags')
        widgets = {'tags': forms.CheckboxSelectMultiple()}


class ProfileTagFilter(forms.Form):
    tags = forms.ModelMultipleChoiceField(queryset=Tags.objects.all(), widget=forms.CheckboxSelectMultiple())