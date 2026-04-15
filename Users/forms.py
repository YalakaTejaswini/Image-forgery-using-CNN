from .models import UserRegister
from django import forms

class User_Register_Form(forms.ModelForm):
    name = forms.CharField(widget=(forms.TextInput(attrs={'class' : 'form-control' ,  'pattern': '[a-zA-Z]+'})) , max_length=50 , required=True)
    
    username = forms.CharField(widget=(forms.TextInput(attrs={'class' : 'form-control' ,  'pattern': '[a-zA-Z]+'})), max_length=50, required=True)
    
    password = forms.CharField(widget=(forms.PasswordInput(attrs={'class' : 'form-control' , 'pattern': '(?=.*\d)(?=.*[a-z])(?=.*[A-Z]).{8,}',
                                                                 'title': 'Must contain at least one number and one uppercase and lowercase letter, and at least 8 or more characters'})) , max_length=50 , required=True)
    
    city = forms.CharField(widget=(forms.TextInput(attrs={'class' : 'form-control' , 'pattern': '[a-zA-Z]+'})) , max_length=50, required=True)
    
    locality = forms.CharField(widget=(forms.TextInput(attrs={'class' : 'form-control'})) , max_length=10 , required=True)
    
    email = forms.EmailField(widget=(forms.TextInput(attrs={'class' : 'form-control' , 'pattern': '[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$'})), required=True )
    
    mobile_no = forms.CharField(widget=(forms.TextInput(attrs={'class' : 'form-control' , 'pattern': '[56789][0-9]{9}'})), required=True , max_length=10)
    
    status =forms.CharField(widget=(forms.HiddenInput(attrs={'class' : 'form-control'})), initial='waiting' , required=True , max_length=10 )
    
    class Meta:
        model = UserRegister
        fields ='__all__'
    