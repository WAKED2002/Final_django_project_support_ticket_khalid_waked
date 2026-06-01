from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Ticket, Category


class TicketForm(forms.ModelForm):
    new_category = forms.CharField(max_length=100, required=False, label="Or Create New Category")
    
    class Meta:
        model = Ticket
        fields = ['title', 'description', 'category', 'status', 'priority']  # ADDED priority
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ticket Title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Describe your issue'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'priority': forms.Select(attrs={'class': 'form-control'}),  # NEW
        }
    
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user
        if user:
            self.fields['category'].queryset = Category.objects.filter(user=user)
            self.fields['category'].required = False
    
    def save(self, commit=True):
        new_category_name = self.cleaned_data.get('new_category', '').strip()
        
        if new_category_name:
            category, created = Category.objects.get_or_create(
                name=new_category_name,
                user=self.user
            )
            self.instance.category = category
        
        ticket = super().save(commit=False)
        return ticket


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Password'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Confirm Password'})