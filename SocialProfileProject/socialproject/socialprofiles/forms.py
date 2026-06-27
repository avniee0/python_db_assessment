from django import forms
from .models import Profile

class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = '__all__'

    def clean_age(self):
        age = self.cleaned_data['age']

        if age < 18:
            raise forms.ValidationError("Age must be at least 18")

        return age