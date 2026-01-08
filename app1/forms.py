from django import forms
from .models import CustomUser,Restaurants,Menu,Booking
from django.contrib.auth.forms import UserCreationForm


class RegForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ['username','email']

class RestauForm(forms.ModelForm):
    class Meta:
        model = Restaurants
        fields = '__all__'

class Menu_add_Form(forms.ModelForm):
    class Meta:
        model = Menu
        fields = '__all__'

class BookingForm(forms.ModelForm):
    date = forms.DateField(widget=forms.DateInput())
    class Meta:
        model = Booking
        exclude = ['customer','restaurant','status']

