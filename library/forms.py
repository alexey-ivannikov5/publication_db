from django import forms
from .models import Publication

class PublicationForm(forms.ModelForm):
    class Meta:
        model = Publication
        fields = [
            'title', 'category', 'short_description', 
            'content', 'image', 'file', 'tags', 'status'
        ]
        widgets = {
            'short_description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Краткая суть публикации...'}),
            'content': forms.Textarea(attrs={'rows': 10}),
            'tags': forms.CheckboxSelectMultiple(),
        }