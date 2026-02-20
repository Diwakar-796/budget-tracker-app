from django import forms 
from core.models import Transaction

# Create your forms here.

class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['title', 'account', 'category', 'amount', 'created_at', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'account': forms.Select(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'created_at': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
