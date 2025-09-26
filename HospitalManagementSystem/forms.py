from django import forms
from .models import doctor , patient
from .models import hospital
from django.forms import TextInput
# class HospitalForm(forms.ModelForm):
#     class Meta:
#         model = hospital
#         fields = ('name', 'address', 'email', 'phone_number', 'pincode', 'description') 
class HospitalForm(forms.ModelForm):
    class Meta:
        model = hospital
        fields = ('name', 'address', 'email', 'phone_number', 'pincode', 'description')


class DoctorForm(forms.ModelForm):
    class Meta:
        model = doctor
        fields = ['name', 'age', 'phone_number', 'email', 'address', 'experience'] 

class PatientForm(forms.ModelForm):
    class Meta:
        model = patient
        fields = ['name', 'age', 'phone_number', 'email', 'address', 'description'] 


    # pincode_regex = RegexValidator(regex=r'[0-9]{6}$', message="Enter a valid Indian pincode.")
    # pincode = models.CharField(max_length=6, validators=[pincode_regex])