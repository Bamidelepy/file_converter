from django import forms
from .models import ConvertedFile

class UploadFileform(forms.form):
    file = forms.FileField()