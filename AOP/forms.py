from django import forms
from .models import ContactHome,Contact


class ContactHome(forms.ModelForm):
    class Meta:
        model = ContactHome
        fields = ['name', 'email', 'phone', 'website_url', 'message']

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'phone', 'website_url', 'message']