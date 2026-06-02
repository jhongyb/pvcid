from django import forms
from .models import Pwd

class DateInput(forms.DateInput):
    input_type = 'date'
    input_formats = ['%Y-%m-%d']

class PwdForms(forms.ModelForm):
    class Meta:
        model=Pwd
        fields=['idnumber','fullname','address','dateofbirth','disability','sex','dateissue','bloodtype','guardian','contact','photo','signature','front','back']
        widgets = {
            'dateofbirth': forms.DateInput(attrs={'type': 'date'}),
            'dateissue': forms.DateInput(attrs={'type': 'date'}),
        }

        labels={
            'idnumber':"ID Number",
            'fullname':"Full Name (First Middle Last Ext)",
            'address':"Street/Purok, Barangay, Municipality, Province",'disability':"Disability",
            'dateofbirth':"Date of Birth",
            'dateissue':"Date Issued",
            'bloodtype':"Blood Type",
        }

     
        
