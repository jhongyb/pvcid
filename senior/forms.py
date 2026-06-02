from django import forms
from .models import Senior


class SeniorForm(forms.ModelForm):
    class Meta:
        model=Senior
        fields=['idnumber','fullname','address','birthplace','dateofbirth','sex','dateissue','photo','signature']
        widgets = {
            'dateofbirth': forms.DateInput(attrs={'type': 'date'}),
            'dateissue': forms.DateInput(attrs={'type': 'date'})
        }

