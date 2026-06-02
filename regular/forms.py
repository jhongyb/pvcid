from django import forms
from .models import Regular_Information

class DateInput(forms.DateInput):
    input_type = 'date'
    input_formats = ['%Y-%m-%d']

class RegularForms(forms.ModelForm):
    class Meta:
        model=Regular_Information
        fields='__all__'
        widgets = {
            'birthday': forms.DateInput(attrs={'type': 'date'}),
            'dateissue': forms.DateInput(attrs={'type': 'date'}),
            'valid': forms.DateInput(attrs={'type': 'date'}),
        }

        labels={
            'idno':"ID Number",
            'firstname':"First Name",
            'lastname':"Last Name",
            'middlename':"Middle Name",
            'extname':"Ext Name",
            'birthplace':"Birth Place (Street/Purok, Barangay, Municipality, Province)",
            'birthday':"Date of Birth",
            'dateissue':"Date Issued",
            'bloodtype':"Blood Type",
            'gsis':"GSIS",
            'philhealth':"PHILHEALTH",
            'tin':"TIN",
            'pagibig':"PAG-IBIG",
            'sss':"SSS",
            'philsys':"PHILSYS NUMBER",
            'blood':"BLOOD TYPE",
            'contact':"CONTACT NUMBER",
            'icoe':"FULL NAME",
            'icoe_address':"ADDRESS",
            'icoe_contact':"CONTACT NUMBER",
        }
