from django import forms
from .models import Post


class PostCreationForm(forms.ModelForm):
        class Meta:
            model = Post 
            fields = ['title', 'author', 'body']

class PostChangeForm(forms.ModelForm):
      class Meta:
            model = Post
            fields = ['title', 'body']