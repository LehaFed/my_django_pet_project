from django import forms
from .models import Mails

class MessageForm(forms.ModelForm):
    class Meta:
        model = Mails
        fields = ('sender_id', 'recipient_id', 'title', 'text', 'date')
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }
