from django import forms
from .models import Profile, Tags, CompanyOffer

class ProfileMaker(forms.ModelForm):
    
    
    class Meta:
        model = Profile
        fields = ('currentCollege', 'description', 'tags')
        widgets = {'tags': forms.CheckboxSelectMultiple()}


class ProfileTagFilter(forms.Form):
    tags = forms.ModelMultipleChoiceField(queryset=Tags.objects.all(), widget=forms.CheckboxSelectMultiple())


class OfferForm(forms.ModelForm):

    class Meta:
        model = CompanyOffer
        fields = ('companyName', 'compConEM', 'compConPhoNum', 'compLoc', 'text',)