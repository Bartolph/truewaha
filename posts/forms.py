from django import forms
from .models import Post, PostImage

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'post_type', 'content']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 10}),
        }

class ImageUploadForm(forms.ModelForm):
    class Meta:
        model = PostImage
        fields = ['image']